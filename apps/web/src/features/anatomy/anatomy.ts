import { fetchData } from "../../shared/data/fetch";
import { find } from "../../shared/dom";
import { whenNear } from "../../shared/environment";
import { startCharacterBrowser } from "./character-browser";
import { Stage } from "./stage";

export function startAnatomy(): void {
  const host = find(".anatomy");
  const stage = new Stage(host);
  whenNear(host, async () => {
    const [characters, glyphs] = await Promise.all([fetchData("characters"), fetchData("glyphs")]);
    startCharacterBrowser(characters, (item) => stage.show(item, glyphs[item.glyph]!));
  });
}
