import os
import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response

app = FastAPI(title="ISPR Media Monitoring Platform API", version="2.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/")
async def serve_dashboard():
    return FileResponse("index.html")

@app.get("/api/health")
async def health_check():
    return {"status": "operational", "sources": 75, "service": "ISPR Media Monitoring"}

@app.get("/api/rss")
async def proxy_rss_feed(url: str = Query(..., description="Target RSS/Atom feed URL")):
    headers = {"User-Agent": "Mozilla/5.0 (compatible; ISPR-MediaMonitor/2.0)"}
    async with httpx.AsyncClient(timeout=12.0, follow_redirects=True) as client:
        try:
            resp = await client.get(url, headers=headers)
            resp.raise_for_status()
            return Response(content=resp.text, media_type="application/xml")
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=int(os.getenv("PORT", 8000)), reload=False)