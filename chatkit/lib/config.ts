import { ColorScheme, StartScreenPrompt, ThemeOption } from "@openai/chatkit";

export const WORKFLOW_ID =
  process.env.NEXT_PUBLIC_CHATKIT_WORKFLOW_ID?.trim() ?? "";

export const CREATE_SESSION_ENDPOINT = "/api/create-session";

export const STARTER_PROMPTS: StartScreenPrompt[] = [
  {
    label: "Estimate meal calories",
    prompt: "Estimate the calories in a balanced lunch for one person.",
    icon: "circle-question",
  },
  {
    label: "Break down a meal",
    prompt: "List the ingredients and estimated calorie count for a chicken vegetable stir-fry.",
    icon: "circle-question",
  },
  {
    label: "Nutrition guidance",
    prompt: "Explain a practical way to build a balanced plate.",
    icon: "circle-question",
  },
];

export const PLACEHOLDER_INPUT = "Ask about meals or nutrition...";

export const GREETING = "How can I help with your nutrition goals today?";

export const getThemeConfig = (theme: ColorScheme): ThemeOption => ({
  color: {
    grayscale: {
      hue: 145,
      tint: 5,
      shade: theme === "dark" ? -1 : -4,
    },
    accent: {
      primary: theme === "dark" ? "#86efac" : "#15803d",
      level: 2,
    },
  },
  radius: "round",
  // Add other theme options here
  // chatkit.studio/playground to explore config options
});
