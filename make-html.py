import os

make_html = lambda video, preview, title: f"""
<div class="item">
    <video muted playsinline loop preload="metadata" data-full="videos/{video}">
        <source src="previews/{preview}" type="video/mp4" />
    </video>
    <p>{title}</p>
</div>
"""

capitalize = lambda word: word[0].upper() + word[1:]

videos = os.listdir("videos/")

for video in videos:
    # Assume filenames: video-1.mp4
    title = " ".join(map(capitalize, video.replace(".mp4", "").split("-")))
    print(make_html(video, video, title))