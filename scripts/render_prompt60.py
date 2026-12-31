import subprocess, time, urllib.parse, urllib.request, os
os.makedirs("out", exist_ok=True); os.makedirs("work45", exist_ok=True)
style="same characters every scene: Kempling proud white rooster big red comb and wattle orange beak rainbow tail red orange yellow green blue, Bu Sari young woman long teal hijab covering chest teal dress big eyes, Pak Leman frail elderly grey hair; 2D cartoon, thick dark brown outlines, big expressive oval eyes, cel shading, painterly background, saturated colors, bright daylight, vertical composition, no text, no subtitles"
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

# Suara: narator perempuan hangat + SFX pintu/koin/tepuk
try:
    subprocess.run(["pip","install","-q","gTTS"],check=False)
    from gtts import gTTS
    teks="Ayam ini mengetuk pintu warung tiap pagi. Diberi jagung, ia malah pergi. Pagi ketiga, ia datang membawa koin emas di paruhnya. Ternyata tuannya, Pak Leman, sedang sakit dan berutang beras sepuluh ribu. Kempling mendengar pesan tuannya: utang harus dibayar, walau badan lemah. Tetangga pun patungan obat dan makanan. Sejak itu Kempling dijuluki ayam paling amanah."
    import glob
    data=b"".join(open(f,"rb").read() for f in sorted(glob.glob("assets-b64/parts/narasi.*")))
    import base64 as b64
    open("work45/narasi.mp3","wb").write(b64.b64decode(data))  # suara manusia perempuan 1 hangat dari kita
except Exception as e:
    print("narasi gagal",e)
# SFX synth: ketuk pintu (0-2s), denting koin (15s), tepuk (45s)
subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i","sine=frequency=180:duration=0.12","-f","lavfi","-i","sine=frequency=180:duration=0.12","-f","lavfi","-i","sine=frequency=180:duration=0.12","-filter_complex","[0]adelay=500|500[a];[1]adelay=1100|1100[b];[2]adelay=1700|1700[c];[a][b][c]amix=3","work45/ketuk.wav"],check=False)


# Suasana hidup: kicau burung pagi, dengung keramaian warung, musik ceria lembut
subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i","sine=frequency=4200:duration=60","-f","lavfi","-i","anoisesrc=color=pink:duration=60:amplitude=0.05","-f","lavfi","-i","sine=frequency=523:duration=60","-filter_complex","[0]tremolo=f=6:d=0.8,volume=0.04[a];[1]lowpass=f=500,volume=0.5[b];[2]tremolo=f=0.5:d=0.6,volume=0.03[c];[a][b][c]amix=3","work45/suasana.wav"],check=False)
# Suara koin jelas: denting emas dua kali, adegan koin 15s dan berbaris 37,5s
subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i","sine=frequency=2637:duration=0.6","-f","lavfi","-i","sine=frequency=3520:duration=0.6","-filter_complex","[0]adelay=15000|15000,volume=1.5[a];[1]adelay=37500|37500,volume=1.5[b];[a][b]amix=2","work45/koin.wav"],check=False)
subprocess.run(["ffmpeg","-y","-v","error","-i","out/cerita-aneh-60detik.mp4","-i","work45/koin.wav","-i","work45/suasana.wav","-i","work45/narasi.mp3","-i","work45/ketuk.wav","-filter_complex","[1:a]atempo=0.92,apad[n];[2:a]apad[k];[n][k][2:a][3:a]amix=4:duration=first[a]","-map","0:v","-map","[a]","-t","60","-c:v","copy","-c:a","aac","out/cerita-aneh-60detik-suara.mp4"],check=False)
import shutil,os
if os.path.exists("out/cerita-aneh-60detik-suara.mp4"): shutil.move("out/cerita-aneh-60detik-suara.mp4","out/cerita-aneh-60detik.mp4")
subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size","-of","default=noprint_wrappers=1","out/cerita-aneh-60detik.mp4"])
