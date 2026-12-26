import type { APIRoute } from "astro";
import { writeAgentSummary } from "../features/share/agent-summary";

export const GET: APIRoute = () => new Response(writeAgentSummary());
