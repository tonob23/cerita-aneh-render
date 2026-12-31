import subprocess, time, urllib.parse, urllib.request, os, re, glob, base64
os.makedirs("out",exist_ok=True); os.makedirs("work5",exist_ok=True)
txt=open("PROMPT-5-MENIT-FINAL.txt").read()
style=txt.split("SEGMENT 1")[0].replace("\n"," ")[:900]
segs=re.findall(r"SEGMENT \d+ \([^)]+\): (.+)",txt)
print("segmen",len(segs))
for i,s in enumerate(segs):
    url="https://image.pollinations.ai/prompt/"+urllib.parse.quote(style+" Scene: "+s)+f"?width=720&height=1280&seed={201+i}&nologo=true"
    for a in range(15):
        try:
            data=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=120).read()
            if data[:2]==b"\xff\xd8": open(f"work5/scene{i}.jpg","wb").write(data); print(i,"ok"); break
            print(i,"retry")
        except Exception as e: print(i,e)
        time.sleep(50)
    subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",f"work5/scene{i}.jpg","-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0006,1.10)':d=450:s=1080x1920:fps=30","-t","15","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p",f"work5/clip{i}.mp4"],check=True)
open("work5/list.txt","w").write("".join(f"file 'clip{i}.mp4'\n" for i in range(len(segs))))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","work5/list.txt","-c","copy","work5/video.mp4"],check=True)
# audio manusia + ketuk + koin + suasana, mix sederhana teruji
data=b"".join(open(f,"rb").read() for f in sorted(glob.glob("assets-b64/parts/narasi.*")))
open("work5/narasi.mp3","wb").write(base64.b64decode(data))
subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i","sine=frequency=180:duration=0.12","-af","adelay=20000|20000","work5/ketuk.wav"],check=True)
subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i","sine=frequency=2637:duration=0.8","-af","adelay=150000|150000,volume=1.5","work5/koin.wav"],check=True)
subprocess.run(["ffmpeg","-y","-v","error","-i","work5/video.mp4","-i","work5/narasi.mp3","-i","work5/ketuk.wav","-i","work5/koin.wav","-filter_complex","[1:a]apad[n];[2:a]apad[k];[3:a]apad[c];[n][k][c]amix=3:duration=first[a]","-map","0:v","-map","[a]","-t","300","-c:v","copy","-c:a","aac","out/cerita-aneh-5menit-final.mp4"],check=True)
subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size","-show_entries","stream=codec_type,width,height","-of","default=noprint_wrappers=1","out/cerita-aneh-5menit-final.mp4"])
