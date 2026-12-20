import hmac
import os

import chainlit as cl
import dotenv
from chainlit.input_widget import Select

dotenv.load_dotenv()

from agents import Runner, SQLiteSession  # noqa: E402
from openai.types.responses import ResponseTextDeltaEvent  # noqa: E402

from src.nutrition_ai.agent import nutrition_agent  # noqa: E402

NUTRITION_FOCUSES = [
    "General nutrition",
    "Calories & food lookup",
    "Meal planning",
    "Food comparison",
]
DEFAULT_NUTRITION_FOCUS = NUTRITION_FOCUSES[0]

STARTER_PROMPTS = [
    (
        "🥗 Estimate meal calories",
        "Estimate the calories in a balanced lunch for one person.",
        "Calories & food lookup",
    ),
    (
        "🍳 Break down a meal",
        "List ingredients and estimate calories for a chicken vegetable stir-fry.",
        "Meal planning",
    ),
    (
        "🥑 Compare foods",
        "Compare avocado and hummus as nutritious snack options.",
        "Food comparison",
    ),
    (
        "🌿 Build a balanced plate",
        "Show me a practical balanced-plate meal idea.",
        "Meal planning",
    ),
]


@cl.on_chat_start
async def on_chat_start() -> None:
    session = SQLiteSession("nutrition_assistant")
    cl.user_session.set("agent_session", session)
    cl.user_session.set("nutrition_focus", DEFAULT_NUTRITION_FOCUS)

    settings = await cl.ChatSettings(
        [
            Select(
                id="nutrition_focus",
                label="Nutrition focus",
                values=NUTRITION_FOCUSES,
                initial_value=DEFAULT_NUTRITION_FOCUS,
                tooltip="Change this anytime to guide the assistant's nutrition responses.",
            )
        ]
    ).send()
    cl.user_session.set("nutrition_focus", settings.get("nutrition_focus", DEFAULT_NUTRITION_FOCUS))

    actions = [
        cl.Action(
            name="starter_prompt",
            payload={"prompt": prompt, "focus": focus},
            label=label,
            tooltip=prompt,
        )
        for label, prompt, focus in STARTER_PROMPTS
    ]
    await cl.AskActionMessage(
        content="""## Nutrition AI Assistant

Get practical food and nutrition information. Estimate calories, compare foods, plan meals, or explore balanced-plate ideas.

**Choose a starter. You can change your nutrition focus anytime from the settings menu.**""",
        actions=actions,
        timeout=3600,
    ).send()


@cl.on_settings_update
async def on_settings_update(settings: dict) -> None:
    focus = settings.get("nutrition_focus", DEFAULT_NUTRITION_FOCUS)
    if focus in NUTRITION_FOCUSES:
        cl.user_session.set("nutrition_focus", focus)
        await cl.Message(content=f"Nutrition focus changed to **{focus}**.").send()


@cl.action_callback("starter_prompt")
async def on_starter_prompt(action: cl.Action) -> None:
    prompt = str(action.payload.get("prompt", "")).strip()
    focus = action.payload.get("focus", DEFAULT_NUTRITION_FOCUS)
    if focus in NUTRITION_FOCUSES:
        cl.user_session.set("nutrition_focus", focus)
    if prompt:
        await cl.Message(content=prompt, author="You", type="user_message").send()
        await respond_to_user(prompt)


@cl.on_message
async def on_message(message: cl.Message) -> None:
    await respond_to_user(message.content)


async def respond_to_user(user_text: str) -> None:
    if not os.getenv("OPENAI_API_KEY", "").strip():
        await cl.Message(
            content="OpenAI API authentication is missing. Add OPENAI_API_KEY to your local `.env` file, then restart Chainlit."
        ).send()
        return

    session = cl.user_session.get("agent_session")
    if session is None:
        await cl.Message(content="The chat session could not be initialized.").send()
        return

    focus = cl.user_session.get("nutrition_focus", DEFAULT_NUTRITION_FOCUS)
    contextual_text = (
        f"The user's current nutrition focus is: {focus}. Use this to tailor the answer, "
        f"but answer their actual question even if it is outside this focus.\n\n"
        f"User's message: {user_text}"
    )

    try:
        result = Runner.run_streamed(nutrition_agent, contextual_text, session=session)
        response = cl.Message(content="")

        async for event in result.stream_events():
            if event.type == "raw_response_event" and isinstance(
                event.data, ResponseTextDeltaEvent
            ):
                await response.stream_token(event.data.delta)

            elif event.type == "raw_response_event" and getattr(event.data, "item", None):
                item = event.data.item
                if getattr(item, "type", None) == "function_call":
                    arguments = getattr(item, "arguments", "")
                    if arguments:
                        with cl.Step(name=item.name, type="tool") as step:
                            step.input = arguments

        await response.update()
    except Exception as exc:
        error_text = str(exc)
        if "401" in error_text or "authentication" in error_text.lower():
            await cl.Message(
                content="OpenAI rejected the API key. Verify OPENAI_API_KEY in `.env`, then restart Chainlit."
            ).send()
        else:
            await cl.Message(content=f"Chat request failed: {error_text}").send()


@cl.password_auth_callback
def auth_callback(username: str, password: str):
    expected_username = os.getenv("CHAINLIT_USERNAME", "")
    expected_password = os.getenv("CHAINLIT_PASSWORD", "")

    if not expected_username or not expected_password:
        return None

    if (
        hmac.compare_digest(username, expected_username)
        and hmac.compare_digest(password, expected_password)
    ):
        return cl.User(identifier="app-user", metadata={"role": "user"})

    return None
