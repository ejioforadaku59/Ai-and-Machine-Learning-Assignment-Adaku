# Exercise 5 — The Playlist Analyser

playlist = [
    ("Essence",         "Wizkid",    208, "Afrobeats"),
    ("Ye",              "Burna Boy", 184, "Afrofusion"),
    ("Lady",            "D'banj",    197, "Afrobeats"),
    ("Ojuelegba",       "Wizkid",    225, "Afrobeats"),
    ("On The Low",      "Burna Boy", 252, "Afrofusion"),
    ("High",            "Burna Boy", 168, "R&B"),
    ("Bounce",          "Adekunle Gold",193,"Pop"),
    ("Pretty Girl",     "Adekunle Gold",176,"Pop"),
    ("Falling",         "Trevor Daniel",143,"Pop"),
    ("Finesse",         "Pheelz",    198, "Afrobeats"),
]

total_secs = sum(s[2] for s in playlist)
hh = total_secs // 3600
mm = (total_secs % 3600) // 60
ss = total_secs % 60

genres = {s[3] for s in playlist}
longest  = max(playlist, key=lambda s: s[2])
shortest = min(playlist, key=lambda s: s[2])
over3    = [s for s in playlist if s[2] > 180]

artist_count = {}
for s in playlist:
    artist_count[s[1]] = artist_count.get(s[1], 0) + 1

print(f"Total duration : {hh:02d}:{mm:02d}:{ss:02d}")
print(f"Unique genres  : {genres}")
print(f"Longest        : {longest[0]} by {longest[1]} ({longest[2]}s)")
print(f"Shortest       : {shortest[0]} by {shortest[1]} ({shortest[2]}s)")
print(f"Over 3 minutes : {len(over3)} songs")
print("\nSongs per artist:")
for artist, count in artist_count.items():
    print(f"  {artist:18} → {count}")