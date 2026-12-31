import subprocess, time, urllib.parse, urllib.request, os
os.makedirs("out", exist_ok=True); os.makedirs("work45", exist_ok=True)
style="2D cartoon, thick dark brown outlines, big expressive oval eyes, cel shading, painterly background, saturated colors, bright daylight, vertical composition, no text, no subtitles"
scenes=[
 "proud white rooster red comb rainbow tail knocking on a small shop door in the morning, surprised woman in long teal hijab opening the door",
 "woman in long teal hijab offering corn to a white rooster rainbow tail, rooster turning away refusing food, small shop",
 "white rooster rainbow tail carrying a shiny gold coin in its beak, amazed woman in long teal hijab hands on cheeks, small shop",
 "frail elderly man grey hair sick in bed at home, loyal white rooster rainbow tail standing beside the bed, warm light",
 "white rooster rainbow tail walking proudly carrying gold coin in beak toward a small shop, amazed neighbors watching",
 "happy neighbors clapping, woman in long teal hijab holding gold coin crying happy tears, proud white rooster rainbow tail in front",
 "close up proud white rooster rainbow tail with gold coin, woman in long teal hijab smiling grateful, neighbors giving medicine and food parcels",
 "warm sunset finale, healthy elderly man smiling sitting outside, white rooster rainbow tail beside him, woman in long teal hijab and neighbors together",
]
for i,s in enumerate(scenes):
    url="https://image.pollinations.ai/prompt/"+urllib.parse.quote(style+", "+s)+f"?width=720&height=1280&seed={101+i}&nologo=true"
    for attempt in range(12):
        try:
            req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
            data=urllib.request.urlopen(req, timeout=120).read()
            if data[:2]==b"\xff\xd8":
                open(f"work45/scene{i}.jpg","wb").write(data); print("scene",i,"ok",len(data)); break
            print("scene",i,"retry",data[:120])
        except Exception as e: print("scene",i,"err",e)
        time.sleep(50)
    else: raise SystemExit(f"scene {i} gagal")
    subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",f"work45/scene{i}.jpg","-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0008,1.12)':d=225:s=1080x1920:fps=30","-t","7.5","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p",f"work45/clip{i}.mp4"],check=True)
open("work45/list.txt","w").write("".join(f"file 'clip{i}.mp4'\n" for i in range(8)))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","work45/list.txt","-c","copy","out/cerita-aneh-60detik.mp4"],check=True)
subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size","-of","default=noprint_wrappers=1","out/cerita-aneh-60detik.mp4"])
