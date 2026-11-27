# Draws the agent roster's themed packs: 16x12 characters as
# crisp-edged SVGs in ../art/<pack>, each one's lit pixels ('e') as <sprite>-eye.svg, and
# the pack's header emblem.svg.
# Usage: python3 draw-packs.py [preview-folder]   (writes art-<pack>.png sheets there)
import sys, struct, zlib, pathlib
from witcher_art import WITCHER
root = pathlib.Path(__file__).resolve().parent.parent / "art"
previews = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
PACKS = {
 "witcher-frontal": WITCHER,
 "hallownest": {
  "bg": "#0d0d14", "status": ["#f0dc8a", "#d95f74", "#8ae6d0"],
  "pal": {"w": "#f4f1ff", "p": "#c8c3e0", "e": "#0d0d14", "c": "#3a3a56", "b": "#55557a",
          "r": "#c62828", "R": "#8a1c1c", "x": "#7a9ab8", "X": "#55708c", "k": "#6f6a8f",
          "g": "#a8d8b8", "G": "#6a9a80", "n": "#5a5670", "N": "#8a86a8", "q": "#1e1e2c"},
  "sprites": {
   "knight": ["....w......w....", "....w......w....", "....ww....ww....", ".....wwwwww.....",
            "....wwwwwwwp....", "....weewweep....", "....weewweep....", "....weewweew....",
            ".....wwwwwp.....", "....cccccccc....", "...cccbbbbccc...", "...cc.cccc.cc..."],
   "hornet": [".....w....w.....", ".....ww..ww.....", "......wwww......", "....wwwwwwww....",
            "....weewweew....", "....weewweep....", ".....wwwwwp.....", "...rrrrrrrrrr...",
            "..rrrRRrrRRrrr..", "..rrRRrrrrRRrr..", "...rrrrrrrrrr...", "....rr.rr.rr...."],
   "quirrel": ["................", "......pppp......", ".....wwwwww.....", "....wwwwkwww....",
            "....wwwwwkwp....", "....weewweep....", "....weewweep....", ".....wwwwwp.....",
            "....xxxxxxxx....", "...xxxXXXXxxx...", "...xxxxxxxxxx...", "....xx....xx...."],
   "grub": ["................", "......gggg......", "....gggggggg....", "...gggggggggg...",
            "..ggeeggggeegg..", "..ggeeggggeegg..", "..ggggqggqgggg..", "..gggggqqggggg..",
            "...GggggggggG...", "....GGggggGG....", ".....GGGGGG.....", "................"],
   "husk": ["................", ".....nnnnnn.....", "...nnNNNNNNnn...", "..nNNNNNNNNNNn..",
            "..nnnnnnnnnnnn..", "...qqeeqqeeqq...", "...qqeeqqeeqq...", "....qqqqqqqq....",
            "...nnnnnnnnnn...", "..nnNNnnnnNNnn..", "..nn.nnnnnn.nn..", "...n..n..n..n..."],
  },
  "emblem": '<path fill-rule="evenodd" d="M5 1.5c.2 4.5 1.4 7 3.4 8.2C6.9 11 6 13 6 15.5 6 19.6 8.7 22.5 12 22.5s6-2.9 6-7c0-2.5-.9-4.5-2.4-5.8 2-1.2 3.2-3.7 3.4-8.2l-1.3.2c-.4 3.6-1.6 5.6-3.4 6.4h-4.6C7.9 7.3 6.7 5.3 6.3 1.7z M7.6 15.5a1.6 2.4 0 1 0 3.2 0a1.6 2.4 0 1 0 -3.2 0z M13.2 15.5a1.6 2.4 0 1 0 3.2 0a1.6 2.4 0 1 0 -3.2 0z"/>',
 },
 "outlaws": {
  "bg": "#1a1410", "status": ["#e0a040", "#c84a3c", "#8aaa4a"],
  "pal": {"H": "#6b5a48", "h": "#2e2620", "b": "#2a201a", "f": "#c8a07a", "F": "#a07850", "e": "#1a1410",
          "B": "#6b5040", "m": "#4a3426", "r": "#a8382a", "R": "#7a2a20", "u": "#8a6e50", "U": "#5e4a36",
          "y": "#d8b878", "Y": "#a08048", "w": "#e4d8c2", "c": "#5a4636"},
  "sprites": {
   "gunslinger": ["....HHHHHHHH....", "....HHHHHHHH....", "....bbbbbbbb....", ".HHHHHHHHHHHHHH.",
            "....ffffffff....", "....feeffeef....", "....fffFFfff....", "....BffffffB....",
            "....BBmmmmBB....", ".....BBBBBB.....", "..cccwwwwwwccc..", ".cccccwwwwccccc."],
   "sharpshooter": ["................", ".....hhhhhh.....", ".....bbbbbb.....", "hhhhhhhhhhhhhhhh",
            "....ffffffff....", "....feeffeef....", "....rrrrrrrr....", "....rrRrrRrr....",
            ".....rrRRrr.....", "......rRRr......", "..cccwwwwwwccc..", ".cccccwwwwccccc."],
   "bounty-hunter": ["................", "......hhhh......", ".....hhhhhh.....", ".....hhhhhh.....",
            "...hhbbbbbbhh...", "....ffffffff....", "....feeffeef....", "....fffFFfff....",
            "...mmmmmmmmmm...", ".....ffmmff.....", "..cccwwwwwwccc..", ".cccccwrrwccccc."],
   "trapper": ["......uuuu......", "....uuUUUUuu....", "...uuuuuuuuuuU..", "...UUUUUUUUUUuU.",
            "....ffffffff.uU.", "....feeffeef.Uu.", "....BffFFffB..U.", "...BBBffffBBB...",
            "...BBBBmmBBBB...", "....BBBBBBBB....", "..uuuwwwwwwuuu..", ".uuuuuwwwwuuuuu."],
   "drifter": ["................", ".....yyyyyy.....", ".....YYYYYY.....", ".yyyyyyyyyyyyyy.",
            "....ffffffff....", "....feeffeef....", "....fffFFfff....", "....ffffffff....",
            ".....fFmmFf.....", "......ffff......", "..cccrrrrrrccc..", ".cccccrRRrccccc."],
  },
  "emblem": '<path d="M4.5 2h5v10.5a2.5 2.5 0 0 0 5 0V2h5v10.5a7.5 7.5 0 0 1-15 0z"/>',
 },
 "mandalorian": {
  "bg": "#0a0a0f", "status": ["#e8c070", "#e85858", "#78c878"],
  "pal": {"v": "#131722", "e": "#131722", "s": "#94b4d0", "d": "#59718a", "h": "#dcebf7",
          "b": "#367aaf", "n": "#224360", "w": "#d6edf7", "B": "#4e789a", "N": "#29465e", "t": "#dfb478",
          "o": "#71825a", "O": "#9fac78", "k": "#3e4936", "r": "#a34d50",
          "g": "#dcb16a", "a": "#896037", "G": "#fff0b9",
          "z": "#000000", "E": "#000000", "j": "#424242", "m": "#757575", "l": "#9e9e9e",
          "R": "#743839", "J": "#444957", "T": "#638f91", "Q": "#c9c9bf", "F": "#e3dfd0",
          "P": "#676f8b", "A": "#8793ab", "C": "#4b526a", "D": "#34384a",
          "u": "#74634a", "U": "#514737", "i": "#332d27", "Y": "#a49363",
          "0": "#4e714e", "1": "#3a553a", "2": "#991b1b", "3": "#731414",
          "4": "#2b402b", "5": "#222822", "6": "#191e19", "7": "#404040",
          "8": "#978969", "9": "#323232", "X": "#e4ac00", "x": "#585858", "V": "#2d352d"},
  "sprites": {
   # Original 35x42 pixel grid: https://www.pixilart.com/art/mandalorian-helmet-1a82862c710769a
   # E marks black visor pixels that also form the status overlay. Pad to 4:3.
   "mando": ["." * 10 + row + "." * 11 for row in (
    "..............zzzzzzz..............",
    "............zzzjjjjjzzz............",
    "..........zzjjzmmmmmzjjzz..........",
    "........zzjjmmzlllllzmmjjzz........",
    ".......zjjmmmlzlllllzlmmmjjz.......",
    "......zjjmmlllzlllllzlllmmjjz......",
    ".....zjjmmllllzlllllzllllmmjjz.....",
    ".....zjmmlllllzlllllzlllllmmjz.....",
    "....zjmmllllllzlllllzllllllmmjz....",
    "....zjmmllllllzlllllzllllllmmjz....",
    "...zjjmmllllllzlllllzllllllmmjjz...",
    "...zjjmmllllllzlllllzllllllmmjjz...",
    "...zjjmmllllllzlllllzllllllmmjjz...",
    "...zjjmmllllllzlllllzllllllmmjjz...",
    "..zzjjmmllllllzlllllzllllllmmjjzz..",
    ".zjzjzzzzzzzzzzzzzzzzzzzzzzzzzjzjz.",
    "zjjzjmmmlllllllllllllllllllmmmjzjjz",
    "zjjzjjmmmmmmmmmmmmmmmmmmmmmmmjjzjjz",
    "zjjzzzzzzzzzEEEEEEEEEEEzzzzzzzzzjjz",
    "zjjzjmzzzzzzEEEEEEEEEEEzzzzzzmjzjjz",
    "zjjzjmmmzzzzzzzzzzzzzzzzzzzmmmjzjjz",
    ".zzzjmmmmllllllzzzzzllllllmmmmjzzz.",
    ".zjzzzzmmmlllllzzzzzlllllmmmzzzzjz.",
    ".zjzzzzzzmmllllzzzzzllllmmzzzzzzjz.",
    ".zjzzzzzzzmmlllzzzzzlllmmzzzzzzzjz.",
    ".zjzzzzzzzzmmllzzzzzllmmzzzzzzzzjz.",
    ".zjzzzzzzzzzmmlzzzzzlmmzzzzzzzzzjz.",
    ".zjzzjjzzzzzmmlzzzzzlmmzzzzzjjzzjz.",
    ".zjzzlljzzzzmmmzzzzzmmmzzzzjllzzjz.",
    ".zjzzllljzzzzmmzzzzzmmzzzzjlllzzjz.",
    ".zjzzlllljjzzmmzzzzzmmzzjjllllzzjz.",
    ".zjzzjllllljzmmzzzzzmmzjllllljzzjz.",
    ".zjzjjllllljzmmzzzzzmmzjllllljjzjz.",
    ".zjzjjjjjlljzzmzzzzzmzzjlljjjjjzjz.",
    ".zjzjjjjjjljzzjzzzzzjzzjljjjjjjzjz.",
    ".zjjjjjjjjjjjzjzzzzzjzjjjjjjjjjjjz.",
    "..zjjjjjjjjjjzjzzzzzjzjjjjjjjjjjz..",
    "...zzjjjjjjjjzjzzzzzjzjjjjjjjjzz...",
    ".....zzzjjjjjzjzzzzzjzjjjjjzzz.....",
    "........zzjjjzjzzzzzjzjjjzz........",
    "..........zzzzjzzzzzjzzzz..........",
    "..............zzzzzzz..............",
   )],
   # Helmet reference: https://crls.501st.com/bhg/bo-katan-the-mandalorian-season-2
   "bo-katan": [
    ".......zzzzzzzzzzzz.............................",
    ".......zlllllllllz..............................",
    ".......zJjjjjjjjz...............................",
    ".......zJz............zzzzzzzz..................",
    ".......zJz.........zzzbbbbbbbbzz................",
    ".......zJz......zzbbbbbbbbbbbbbbzzz.............",
    ".......zJz.....zNbbbbzzzFFzzFFbbbbbz............",
    ".......zJz....zbbbbzFFzzFFzzFFzFbbbbz...........",
    ".......zJz...zzbzzzzzFFzzFFzFFzzzzzbbz..........",
    ".......zJz..zzbbFFzzzzFFzFFzFFzzzzzzNbz.........",
    ".......zJz..zNbFFFFFFzzFFzFzFzzFFzzzzNN.........",
    ".......zJz..zbFFFFFFFFFzFFFFFzFFzzFFFFNz........",
    ".......zJz.zNNFFFQQQJFFFFFFFFFFJJQQQFFNz........",
    ".......zJz.zNFFFQjjjQJzJFFFFFFzJQjjjQFFNz.......",
    ".......zJzzNNFFQjjjjjQJzzzFzzzJQjjjjjQFNz.......",
    ".......zJjjjFFJQjjjjjQJzzzFzzzJQjjjjjQFFjzz.....",
    ".......zJjjjQFFJQjjjQJJJzzFzzJJJQjjjQJJFjjz.....",
    ".......zJjljQzFJJQQQJJJJzzzzzJJJJQQQJFzNjjz.....",
    ".......zzjljbQzzJFFFFFFFFzzzFFFFFFFJzzQNjjz.....",
    ".........jjjbQFzzzFFFFFFFzzzFFFFFFzzzFBjjjz.....",
    ".........jjjbbQFzEzzzzFFFFzFFFFzzzEzzQBjjjz.....",
    ".........jjjbbQFFzEEzzzzFFzFFzzzEEzzFQBjjjz.....",
    ".........zjNNbQQFFFzEEzzzFFFzzzEzzFFdQNNjz......",
    "..........zNNdbQFFFFzzzzzzzzzzzzzFFdQBNNNz......",
    "..........zNNbdQQFFFFFzzzzzzzzzQBFFdQBNNNz......",
    "..........zNNbdbQQFBFFFzzzzzzzzFFFFQBBNNNz......",
    "..........NNNbbdQQFFFFFzzzzzzzFFFFQQBBNNNNz.....",
    "..........NNNNbdbQQFFFFFzzzzzzFFFFQBBNNNNNz.....",
    ".........zNNNNNbbQQFFFFFzzzzzzFFFQBBNNNNNz......",
    ".........zzNNNNbbbQQFFFFzzzzzzFFQQBBNNNNz.......",
    "..........zzzNNNbbQQQFFFzzzzzzFFQBBNNNNz........",
    "............zzNNNbbQQFFFFzzzzFFQBBNNNNz.........",
    ".............zzzNNNbQQFFFzzzzFQBNNNNz...........",
    "...............zzzNNbQQQFzzzzQQNNNNz............",
    ".................zzzzzQQQzzzzQzzz...............",
    ".......................zzzzzzzz.................",
   ],
   # Helmet reference: https://crls.501st.com/bhg/paz-vizsla
   "paz-vizsla": [
    "................................................",
    ".....................zzzzzz.....................",
    ".................zzzAAAADCPzz...................",
    "................zzAAAAAADPCCCzz.................",
    "..............zzAAAAAAAADPPCCCCP................",
    ".............zAAAAPPPPPADPPPCCCCP..jAAAAAz......",
    "............zPAAAlPPPPPADPPPPCCCCC.jjjjjjj......",
    "............zAAPPPPPPPPADPPPPCCCCCCjPPPPPz......",
    "...........zPAPPPPPPPPPADPPPPPCCCCCjjjjjjz......",
    ".......zzzzzPPPPPPPPPPPADPPPPPCCCCCjjjjzzz......",
    ".......DDDDDPPPPPDDDDDPADPPPPPCCCCCjjjjDz.......",
    ".......DDDDDPPPPPPPPDPPADPPPPPPCCCCjjjjDz.......",
    ".......DDDDPCCCCCCCCCCCCCCCCCCCCCCCCjjjDz.......",
    ".......DDDDPPAAAAAAAAAAAAAAAAAAAAAACDDDDz.......",
    ".......DlDDCzzzzzzzzzzzzzzzzzzzzzzzCCDlDz.......",
    ".......DlDDCCzzzzzzEEEEEEEEEzzzzAzzCCDlDz.......",
    ".......zlDDCCCzzzzzzzzzzzzzzzzCCCCCCCDlDz.......",
    ".......zlDDCPPCCCCCCCzzzzzzCCCCCCCPPCDlDz.......",
    ".......zlDCCDDPPPPCCCzzzzzzCCPPPPPDDCDlDz.......",
    ".......zlDCCDDDDDDPPCzzzzzCCPDDDDDDDCDlDz.......",
    ".......zlDCCDDDDDDDCPzzzzzPPCDDDDDDDCDlDz.......",
    "........DDCCDDDDDDDCCzzzzzCCDDDDDDDDCDDz........",
    "........zzCCDDDDDTDDCzzzzzCCDDDTDDDDCDD.........",
    ".........zzCDDDDTTTTDzzzzzCDDDDTTDDDCDz.........",
    ".........zzCDDDTTTTTDzzzzzDDDDTTTTDDCz..........",
    "..........zCDDTTTTTTDzzzzzDDDTTTTTTDzz..........",
    "..........zCPDDTTTTTTzzzzzDDTTTTTTDDzz..........",
    "..........zzCPDDTTTTTzzzzzDDTTTTTDDPz...........",
    "..........zzzCPDTTTTDCzzzzDDTTTTDPCz............",
    "...........zzzCDDTTTDCzzzzDDTTTDPCzz............",
    "............zzCDDDTTTCzzzzDTTTDDPzz.............",
    "............zzzPDDDDTCzzzzDTDDDDzzz.............",
    ".............zzCPDDDDCzzzzDTDDDPzz..............",
    "..............zzzPPCDCzzzzDCCPPCzz..............",
    "................zzzPPCCCCCCCPzzzz...............",
    "...................zzzzzzzzzz...................",
   ],
   # Supplied artwork: original 41x58 grid, padded to 4:3 without stretching.
   # E marks existing black visor pixels for the separate status overlay.
   "boba-fett": ["." * 80] + ["." * 19 + row + "." * 20 for row in (
    ".zzzzzzzz................................",
    ".z999999z................................",
    ".z999999z................................",
    ".z9999zz.................................",
    ".z9zzz...................................",
    ".z9z.....................................",
    ".zmz.....................................",
    ".zmz.....................................",
    ".zmz.....................................",
    ".zmz.....................................",
    ".zmz............zzzzzzzzzz...............",
    ".zmz........zzzz0000000000zzzz...........",
    ".zmz.....zzz000000000000000000zzz........",
    ".zmz...zz111111000000000000000000zz......",
    ".zmz..z1111111111000000000000000000z.....",
    ".zmz..z1111111111100000000000000000z.....",
    ".zmz.z111111111111000000000000000000z....",
    ".zmz.z111111111111100000000000000000z....",
    ".zmz.z111111111111100000000000000000z....",
    ".zmzz111111111111110000000000zz000000z...",
    ".zmzz11111111111111100000000zxmzz0000z...",
    ".zmzz11111111111111500V00000zxxmmz000z...",
    ".zmzz11111111111155500VVV0000zxxxz000z...",
    ".zmz111111111111111500V0000000zzz0X0X0zz.",
    ".zmz1111111111111111000000000000X0X0X0zmz",
    ".zmz1111111111111111000000000000X0X0X0zmz",
    "z8mz1111111111111111000000000000000000zmz",
    "z8mzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzmz",
    "z8mz3333333333333333222222222222222222zmz",
    "z8mz3333333333333333222222222222222222zmz",
    "z88z3zzzzzzzzzEEEEEEEEEE77777777zzzzz2z0z",
    "z88z3zzzzzzzzzEEEEEEEEEEz77777777zzzz2z0z",
    "z88z33zzzzzzzzEEEEEEEEEEz77777777zzz22z0z",
    "z88z333333zzzzzzzzzzzzzzzz777777222222z0z",
    "z88zzz333333333zzzzzzzzzzz7222222222zzz0z",
    ".z8z66zz3333333333zzzzzz2222222222zz55z0z",
    ".z8z6666zz33333333zzzzzz22222222zz5555z0z",
    ".z8z666666zz333333zzzzzz222222zz555555z0z",
    ".z8z66666666zz3333zzzzzz2222zz55555555z0z",
    ".z8z6666666666z333zzzzzz222z5555555555z0z",
    ".z8z6666666666z333zzzzzz222z5555555555z0z",
    ".z8z66666666666z33zzzzzz22z55555555555z0z",
    ".z8z6666zzzz666z33zzzzzz22z555zzzz5555z0z",
    ".z8z666z4444z66z33zzzzzz22z55z0000z555z0z",
    ".z8z66z444444z6z33zzzzzz22z5z000000z55z0z",
    ".z8z66z444444z6z33zzzzzz22z5z000000z55z0z",
    ".z8z66z4444444zz33zzzzzz22zz0000000z55z0z",
    ".z8z6z44444444zz33zzzzzz22zz00000000z5z0z",
    ".z8z6z444444444z33zzzzzz22z000000000z5z0z",
    ".z8z6z444444444z33zzzzzz22z000000000z5z0z",
    "..zzz4444444444z33zzzzzz22z0000000000zzz.",
    ".....zz444444m4z33zzzzzz22z00000000zz....",
    ".......z44444444z3zzzzzz2z00000000z......",
    "........z4444444z3zzzzzz2z0000000z.......",
    ".........zz44444z3zzzzzz2z00000zz........",
    "...........zz444z3zzzzzz2z000zz..........",
    ".............zz4z3zzzzzz2z0zz............",
    "...............zzzzzzzzzzzz..............",
   )] + ["." * 80],
   # Helmet reference: https://www.sideshow.com/collectibles/star-wars-the-armorer-hot-toys-908149
   "armorer": [
    "................................................",
    "...........z........J...J....J........z.........",
    "...........Cz.......lzzzGzzz.l.......zP.........",
    "...........AC....zzzuYYYgYYYYzz......AP.........",
    "...........CCz..zzUuYYGYgYYYYYuuUz..zPP.........",
    "...........CCCzzUuuuYYGYgYYYYYYuuUzzPPP.........",
    "..........zCCCzUUuuYYYGYgYYYYYYuuuUUPPz.........",
    "..........zCCUUUuuuYYYGYgYYYYYYuuuUUUPz.........",
    "..........zCuUUUuuuYYYGYgYYYYYYYuuUUuUz.........",
    "..........zCuUUUuuuYYYYYgYYYYYYYuuuUuUz.........",
    "..........zzuUUUuuuYYYYYgYYYYYYYuuuUUuU.........",
    "..........zuUUUUUuuYYYYYgYYYYYYYuuuUUuUz........",
    "..........zuUUUUUuuuYYYYgYYYYYYYuuUUUUuU........",
    "..........zuUUUUUuuuYYYYgYYYYYuuuuUUUUuUz.......",
    ".........zUUUUYYYYYYYYYYgYYYYuYYYYYYUUUUz.......",
    ".........zUuYYuuuuuuYYuYYYYuYYuuuuuuYYUUU.......",
    ".........UYYuuuuuuuuuuYYuYYYuuuuuuuuuuYYUz......",
    "........uYYYuuzzzzzuuuuYYYuYuuuuzzzzzuuYYz......",
    ".......zuYYYzzzzzzzzzuuYYgYYuuzzzzzzzzzYYzz.....",
    ".......zYlYYugzEEzzzzzzYYgYYzzzzzEEEzguYlYz.....",
    ".......zYYYYuuggzEEEzzzzYgYzzzzEEzzggzuYYYz.....",
    ".......zYYYYuuuzggggggzzYgYzzggggggzzuuYYYz.....",
    ".......zYYYUuuuuuuzzzYzzYgYzzYzzuuuuuUuYYYz.....",
    ".......zYYYUUuUUUuuuuYzzYYzzzYuuuUUUYUuYYYz.....",
    ".......zYzUUUUuuuuuuuYzzzzzzzYuuUYYYUUUuuzz.....",
    ".......zzziiiiiuuuuuuzYzzzzzYzuUUYYYiiiuzzz.....",
    "........zziiiiiiuuuuuuYzzzzzYuUUYYYiiiiUzz......",
    "........zUiiiiiiiuuUuuYzzzzzYUUUYYiiiiiiuz......",
    "........ziiiiiiiiiuuuuYzzzzzYUUYYiiiiiiiUzz.....",
    ".......zuiiiiiiiiiiUUuYzzzzzYUUUiiiiiiiiiuz.....",
    ".......zUiiiiiiiiiiUUuYzzzzzYUUiiiiiiiiiiUzz....",
    "......zuUUYYiiiiiiiUUuuYzzzYzUUiiiiiiiiUYUuz....",
    "........zzuuYYiiiiiiUUuYzzzYUUiiiiiiUUYYuzz.....",
    "..........zzzuYYYYUiUUuYzzzYUUiiiYYYYYuzz.......",
    "..............zzzzYYYuuYzzzYUYYYYzzzzzzz........",
    ".................zzzzzzzzzzzzzz.................",
   ],
  },
  "emblem": '<path fill-rule="evenodd" d="M12 2a8 8 0 0 1 8 8v8l-5 4H9l-5-4v-8a8 8 0 0 1 8-8zM6 10v3h4.5v7h3v-7H18v-3z"/>',
 },
}
def svg(rows, pal, only=None):
    rects = []
    w, h = len(rows[0]), len(rows)
    assert 3 * w == 4 * h, (w, h)
    for y, row in enumerate(rows):
        assert len(row) == w, (row, len(row))
        x = 0
        while x < w:
            ch = row[x]; n = 1
            while x + n < w and row[x + n] == ch: n += 1
            if ch != "." and (not only or ch in ("e", "E")):
                rects.append(f'<rect x="{x}" y="{y}" width="{n}" height="1" fill="{"#000000" if only else pal[ch]}"/>')
            x += n
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="16" height="12" shape-rendering="crispEdges">\n'
            + "\n".join(rects) + "\n</svg>\n")
hexrgb = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
for pack, P in PACKS.items():
    out = root / pack; out.mkdir(parents=True, exist_ok=True)
    for name, rows in P["sprites"].items():
        (out / f"{name}.svg").write_text(svg(rows, P["pal"]))
        (out / f"{name}-eye.svg").write_text(svg(rows, P["pal"], only=True))
    (out / "emblem.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">{P["emblem"]}</svg>\n')
    if previews is None:
        print(pack, "drawn"); continue
    states = P["status"] + [None]; K, PAD = 8, 18
    W = PAD + 4 * (16 * K + PAD); H = PAD + len(P["sprites"]) * (12 * K + PAD)
    bg = hexrgb(P["bg"]); img = [[bg] * W for _ in range(H)]
    for r, rows in enumerate(P["sprites"].values()):
        for c, st in enumerate(states):
            ox = PAD + c * (16 * K + PAD); oy = PAD + r * (12 * K + PAD)
            for y in range(12 * K):
                row = rows[y * len(rows) // (12 * K)]
                for x in range(16 * K):
                    ch = row[x * len(row) // (16 * K)]
                    if ch == ".": continue
                    col = hexrgb(st if (ch in ("e", "E") and st) else P["pal"][ch])
                    if st is None: col = tuple(int(v * 0.45 + b * 0.55) for v, b in zip(col, bg))
                    img[oy + y][ox + x] = col
    raw = b"".join(b"\x00" + bytes(v for px in row for v in px) for row in img)
    ck = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    (previews / f"art-{pack}.png").write_bytes(b"\x89PNG\r\n\x1a\n" + ck(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)) + ck(b"IDAT", zlib.compress(raw)) + ck(b"IEND", b""))
    print(pack, sorted(p.name for p in out.iterdir() if not p.name.endswith("-eye.svg")))
