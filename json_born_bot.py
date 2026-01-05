import gzip
import json
from sys import argv, stderr, stdin
from os import path

standardfile = "test.json.gz"
standardstage = "stage-2@0.1"

def find_bot_pos(screen,bot_index):
    screen = screen.split("\n")
    emoji_part = screen[0][screen[0].find("Score:"):]
    if bot_index == "0":
        emoji_part = emoji_part[emoji_part.find("121m")+4:emoji_part.find("121m")+5]
    else:
        emoji_part = emoji_part[emoji_part.find("121m"):]
        if emoji_part.find(": ") != -1:
            emoji_part = emoji_part[emoji_part.find(": ")+2:emoji_part.find(": ")+3]
        else:
            return [[-1,-1],False]
    
    xpos = 0
    ypos = 0
    for line in screen[1:]:
        if line[0:line.rfind("\033[0m")].find(emoji_part) != -1:
            xpos = line[0:line[0:line.rfind("\033[0m")].find(emoji_part)].count("\033[0m")
            break
        ypos += 1
    return [xpos,ypos],True

def main(json_file,bot_index):
    print(f"JSON Born replay bot, using file{json_file} and looking for bot {bot_index} (0 = 1st, 1 = 2nd)",file=stderr, flush=True)
    global standardfile
    global standardstage

    if json_file == "":
        print("!WARNING, using standardfile!",file=stderr, flush=True)
        json_file = standardfile
    uncompressed = ""
    try:
        # gz_file = open(json_file,"rb")
        with gzip.open(path.abspath(json_file),"rb") as gz_file:
            uncompressed = gz_file.read()

    except Exception as e:
        print(f"Error while uncompressing:\n{e}",file=stderr, flush=True)
        uncompressed = "nogz?"
    if uncompressed == "nogz?":
        try:
            uncompressed = "".join(open(json_file,"r").readlines())
        except Exception as e:
            uncompressed = "nope"
            print("cannot uncompress or read as text file, please check input. Bot will always WAIT. Error:{e}",file=stderr, flush=True)

    bot_poses = []

    if uncompressed != "nope":
        json_in = json.loads(uncompressed)
        try:
            for frame in json_in["frames"]:
                pos, result = find_bot_pos(frame["screen"],bot_index)
                if result == True:
                    bot_poses.append(pos)

                else:
                    print(f"No bot position available, or read error -_-",file=stderr, flush=True)
                    break
        except Exception as e:
            print(f"{e} error in json file, sorry, Bot will always WAIT",file=stderr, flush=True)

    else:
        json_in = ""

    first_tick = True

    tick = 0
    move = "X"
    for line in stdin:
        data = json.loads(line)
        if first_tick:
            config = data.get("config", {})
            stage_key = config.get("stage_key")
            if json_file == standardfile and stage_key != "stage-2@0.1":
                print(f"Stage not matching for standardfile, should be {standardstage} but found {stage_key}",file=stderr, flush=True)
        if (tick + 1 < len(bot_poses)):
            if bot_poses[tick+1][0] != bot_poses[tick][0]:
                if bot_poses[tick+1][0] > bot_poses[tick][0]:
                    move = "E"
                else:
                    move = "W"
            elif bot_poses[tick+1][1] != bot_poses[tick][1]:
                if bot_poses[tick+1][1] > bot_poses[tick][1]:
                    move = "S"
                else:
                    move = "N"
        tick += 1
        print(move, flush=True)
        first_tick = False


if __name__ == "__main__":
    if len(argv) == 3:
        main(argv[1],argv[2])
    if len(argv) == 2:
        main(argv[1],"0")
    else:
        main("","0")