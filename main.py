import os

ENTRY = """MISO:9yo,4-head chibi,round cheeks,amber eyes,copper bob,left star clip,freckle triangle,teal scarf,mustard overalls,red boots;#B5532A/#0E7C7B/#E9B44C.
1 REF front/3-4/profile/back+neutral/smile/surprise,same outfit;save 3 hero refs/seed/prompt;LoRA/adapter if supported:20 frames,trigger miso_q,else image-ref/shot.
2 SHOT 'miso_q,[ACT],[PLACE],35mm,eye-level,soft window light,flat cel+paper grain' NEG 'redesign,age/hair/outfit change,extra fingers,text,photoreal'.9:16,24fps,5s,motion.35.
3 LOCK seed/refs/wardrobe/props/set;last frame=next first,match-cut;match eyeline/direction;1 change/shot;log seed/prompt.
4 VOICE bright child,+2st,150wpm;dialogue-first,cut to lines,lip-sync closeups,check plosives;ambience-24dB,music-18dB ducked,SFX on beats,pre-punchline pause.
5 QC upscale2x post-edit,interpolate pans only,deflicker,inpaint hands/faces,color-match refs;export H.264 CRF18,48kHz.
FIX drift:ref up,motion down;flicker:same seed/light;lips:shorter line+frontal;mush:simplify bg."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
