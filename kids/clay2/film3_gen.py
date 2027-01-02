"""Writes film3_race.json: "The Race" (ሩጫው) with an Amharic narrator.
Starts from kids/clay/film_race.json (the acted story) and adds one narration line per shot:
narr = [[frame_in_shot, text, est_seconds]]. Lines are short so they fit the shot; a shot that a
line would overrun gets tail frames (the last pose holds). Once the real voice is recorded, the
true lengths go in film3_voice.json and this script fits the shots to them.

  python film3_gen.py            -> kids/clay2/film3_race.json
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'clay', 'film_race.json')
OUT = os.path.join(HERE, 'film3_race.json')
VOICE = os.path.join(HERE, 'film3_voice.json')   # optional: {"S02": 6.4, ...} real clip lengths in seconds
FPS = 24

# One line per shot, in plain storybook Amharic for small children. (frame the line starts, text)
NARR = {
    'S01': (30, 'ሩጫው።'),
    'S02': (14, 'ቡቡ ፈጣን ፍየል ነው። ቾምቤ ደግሞ ቀስ ብሎ ነው የሚሄደው።'),
    'S03': (8, 'ቡቡ ተመካ፦ «ማንም አይቀድመኝም! ና እንወዳደር!»'),
    'S04': (6, 'ተዘጋጁ… ሂዱ!'),
    'S05': (6, 'ቡቡ እንደ ነፋስ በረረ። ቾምቤ ግን ቀስ ብሎ ቀጠለ።'),
    'S06': (20, '«ገና ሩቅ ነው» አለ ቡቡ፣ እና ዛፍ ስር ተኛ።'),
    'S07': (16, 'ቾምቤ ግን አላቆመም። ቀስ ብሎ፣ በጸጥታ አለፈው።'),
    'S08': (8, 'ቡቡ ሲነቃ… «ወይኔ!»'),
    'S09': (4, 'ቾምቤ ግን ወደ መስመሩ ቀረበ።'),
    'S10': (28, 'ቾምቤ አሸነፈ!'),
    'S11': (30, 'ቀስ በቀስ እንቁላል በእግሩ ይሄዳል። ትጋት ያሸንፋል።'),
}


# Camera fixes for the new meadow (the old S10 camera looked through the near finish post).
CAM = {
    'S10': [[0, 3.05, -0.46, 0.10, 2.55, 0.0, 0.10, 34], [120, 3.08, -0.40, 0.10, 2.74, 0.0, 0.10, 36]],
}


def est_seconds(text):
    """Rough length of a calm storybook read: about 5 syllables (fidel) a second, plus pauses."""
    fidel = sum(1 for ch in text if '\u1200' <= ch <= '\u137f' and ch not in '፡።፣፤፥፦፧፨')
    pauses = sum(text.count(p) for p in '።፣፦…!»')
    return round(fidel / 5.0 + 0.35 * pauses, 2)


def main():
    film = json.load(open(SRC))
    real = json.load(open(VOICE)) if os.path.exists(VOICE) else {}
    film['title'] = 'ሩጫው (The Race) v3'
    total = 0
    for shot in film['shots']:
        if shot['name'] in CAM:
            shot['cam'] = CAM[shot['name']]
        f0, text = NARR[shot['name']]
        sec = real.get(shot['name'], est_seconds(text))
        shot['narr'] = [[f0, text, sec]]
        need = f0 + int(round(sec * FPS)) + 10          # 10 frames of air after the line
        if need > shot['frames']:
            shot['hold_tail'] = need - shot['frames']     # extra frames hold the last pose and camera
            shot['frames'] = need
        total += shot['frames']
        print(shot['name'], shot['frames'], f'{sec:.1f}s', text)
    json.dump(film, open(OUT, 'w'), ensure_ascii=False, indent=1)
    print('wrote', OUT, total, 'frames', f'{total / FPS:.1f}s')


if __name__ == '__main__':
    main()
