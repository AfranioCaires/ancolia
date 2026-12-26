export const PACKAGE = "ancolia-mono";

export const MANAGERS = {
  npm: "npm install",
  pnpm: "pnpm add",
  yarn: "yarn add",
  bun: "bun add",
};
export type Manager = keyof typeof MANAGERS;
export const DEFAULT_MANAGER: Manager = "npm";

export const installCommand = (manager: Manager): string => `${MANAGERS[manager]} ${PACKAGE}`;
