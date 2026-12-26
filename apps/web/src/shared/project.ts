export const NAME = "Ancolia Mono";
export const TAGLINE = "Monospaced font for code";
export const DESCRIPTION =
  "Variable, open source monospace typeface for code, with ligatures, four axes and more than 700 languages.";

export const REPOSITORY = "https://github.com/AfranioCaires/ancolia";
export const RELEASES = `${REPOSITORY}/releases`;
export const LATEST_RELEASE = `${RELEASES}/latest`;
export const LICENSE = `${REPOSITORY}/blob/main/LICENSE`;

type IssueTemplate = "icon_request.yml" | "language_request.yml";

export const issueAddress = (template: IssueTemplate, title: string): string =>
  `${REPOSITORY}/issues/new?${new URLSearchParams({ template, title })}`;
