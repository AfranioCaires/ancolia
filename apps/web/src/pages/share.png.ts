import type { APIRoute } from "astro";
import sharp from "sharp";
import { drawShareImage } from "../features/share/share-image";

export const GET: APIRoute = async () => {
  const image = await sharp(new TextEncoder().encode(drawShareImage())).png().toBuffer();
  return new Response(new Uint8Array(image));
};
