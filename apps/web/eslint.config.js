import astro from "eslint-plugin-astro";
import { defineConfig, globalIgnores } from "eslint/config";
import typescript from "typescript-eslint";

const MAX_FILE_LINES = 200;
const MAX_FUNCTION_LINES = 40;

export default defineConfig(
  globalIgnores(["dist/", ".astro/", ".vercel/", "src/generated/"]),
  typescript.configs.recommended,
  typescript.configs.stylistic,
  astro.configs.recommended,
  {
    files: ["src/**/*.ts"],
    rules: {
      "@typescript-eslint/no-non-null-assertion": "off",
      "@typescript-eslint/no-magic-numbers": ["error", { ignore: [-1, 0, 1, 2] }],
      "max-lines": ["error", { max: MAX_FILE_LINES, skipBlankLines: true, skipComments: true }],
      "max-lines-per-function": ["error", { max: MAX_FUNCTION_LINES, skipBlankLines: true }],
      "no-nested-ternary": "error",
      "no-restricted-syntax": [
        "error",
        { selector: "IfStatement[alternate]", message: "Return early instead of using else." },
      ],
    },
  },
  {
    files: ["src/shared/**"],
    rules: {
      "no-restricted-imports": [
        "error",
        {
          patterns: [
            { group: ["**/features/**"], message: "Features use shared, never the reverse." },
          ],
        },
      ],
    },
  },
);
