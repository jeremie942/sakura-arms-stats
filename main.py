import msgpack
import json

def open_replay(path):
    try:
        with open(path, 'rb') as file:
            replay = msgpack.unpackb(
                file.read(),
                raw = False,
                strict_map_key = False,
            )
        return replay
    except FileNotFoundError:
        print("{} n'existe pas".format(path))
        return None

def save_replay_json(replay, path):
    with open(path, 'w', encoding="utf-8") as file:
        json.dump(
            replay,
            file,
            indent=4,
            ensure_ascii=False
        )
    print("{} a bien été sauvegarder".format(path))

replay = open_replay("replays/win.reply")
# save_replay_json(replay, "json_files\win.json")
print(replay.keys())
print(replay['LocalPlayerId'])



# replay['PlayerMeta'] contient les noms des deux joueurs ou du bot
# replay['CharaIds'] id des personnages que j'ai pris