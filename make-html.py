import os

VIDEOS_DIR = "videos/"
TEMPLATE = "template.html"
OUT_HTML = "index.html"

make_html = lambda video, preview, title: f"""
<div class="item">
    <video muted playsinline loop preload="metadata" data-full="videos/{video}">
        <source src="previews/{preview}" type="video/mp4" />
    </video>
    <p>{title}</p>
</div>
"""

capitalize = lambda word: word[0].upper() + word[1:]

if __name__ == "__main__":
    videos = os.listdir(VIDEOS_DIR)

    with open(TEMPLATE, "r") as f:
        template = f.read()

    videos_html = ""
    for video in videos:
        title = " ".join(map(capitalize, video.replace(".mp4", "").split("-")))
        videos_html += make_html(video, video, title)
        
    with open(OUT_HTML, "w") as f:
        f.write(template.replace("{videos_html}", videos_html))
