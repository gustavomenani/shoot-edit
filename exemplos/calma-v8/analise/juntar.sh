FF=/c/Users/USUARIO/Documents/LosslessCut-win-x64/resources/ffmpeg.exe
n=$(ls c2/*.ok | wc -l); [ $n = 24 ] || { echo "only $n chunks"; exit 1; }
ls c2/*.mp4 | sed "s/.*/file '&'/" > list.txt
"$FF" -v error -y -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 384k -aac_tns 0 -aac_pns 0 -movflags +faststart out.mp4 && ls -la out.mp4
