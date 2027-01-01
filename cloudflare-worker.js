// Cloudflare Worker: keeps PIXABAY_API_KEY on the server, not in public website code.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === "OPTIONS") {
      return new Response(null, {
        headers: corsHeaders(request, env)
      });
    }
    if (request.method !== "GET") {
      return json({ error: "Method not allowed" }, 405, request, env);
    }
    const query = (url.searchParams.get("q") || "nature landscape").slice(0, 100);
    if (!env.PIXABAY_API_KEY) {
      return json({ error: "Server API key is not configured" }, 500, request, env);
    }
    const upstream = new URL("https://pixabay.com/api/videos/");
    upstream.searchParams.set("key", env.PIXABAY_API_KEY);
    upstream.searchParams.set("q", query);
    upstream.searchParams.set("video_type", "all");
    upstream.searchParams.set("per_page", "20");
    upstream.searchParams.set("safesearch", "true");
    try {
      const response = await fetch(upstream.toString(), {
        headers: { "Accept": "application/json" }
      });
      const body = await response.text();
      return new Response(body, {
        status: response.status,
        headers: {
          ...corsHeaders(request, env),
          "Content-Type": "application/json; charset=utf-8",
          "Cache-Control": "public, max-age=300"
        }
      });
    } catch (error) {
      return json({ error: "Video provider is temporarily unavailable" }, 502, request, env);
    }
  }
};

function corsHeaders(request, env) {
  const origin = request.headers.get("Origin") || "";
  const allowed = (env.ALLOWED_ORIGIN || "*").split(",").map(s => s.trim());
  const allowOrigin = allowed.includes("*") || allowed.includes(origin) ? (allowed.includes("*") ? "*" : origin) : "null";
  return {
    "Access-Control-Allow-Origin": allowOrigin,
    "Access-Control-Allow-Methods": "GET, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin"
  };
}
function json(data, status, request, env) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { ...corsHeaders(request, env), "Content-Type": "application/json; charset=utf-8" }
  });
}
