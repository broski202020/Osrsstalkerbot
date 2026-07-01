import json
import urllib.request
import urllib.parse
import time
import os
import discord
from discord.ext import commands
from discord import app_commands

DB_FILE = "baselines.json"

DEFAULT_BASELINES = {
    "spaider mahn": 49797, "Wildy Taxmen": 25766, "ViolateYou": 18631, "Valtakirja": 18308,
    "Shezzza": 17053, "Stidi": 16240, "Vrijer": 10659, "uncle minato": 9904, 
    "LRG": 9850, "Venny Leader": 9489, "spider masss": 9084, "F A L C O N": 7917, 
    "9NA": 7591, "Darjow": 7555, "ip 8": 7160, "NO way JEFE": 6513, 
    "ScubaSteveOG": 6454, "King Teare": 6121, "C a m e l": 5707, "Bardock-22": 5346, 
    "Weed Farm": 5176, "Bombbsquad": 5077, "HmoobXyooj28": 5036, "UNKICKABLE": 4987, 
    "Hellpayer": 4710, "87v": 4417, "Reniculous": 4169, "Jacko1990": 3830,
    "RIGOUR n AUG": 3730, "SR BAKERR": 3604, "MR G0RD0N": 3375, "Haematolysis": 3297, 
    "Dj_Av_Valenl": 3229, "Zukuna irl": 3220, "R1ZI_KING_OP": 3156, "peerks": 2997, 
    "KroosBandido": 2902, "IJEAN_GREYI": 2797, "Khaleee": 2758, "Rustyy Iron": 2736, 
    "Frosty Bag": 2621, "S000000000S": 2564, "FTP Jams": 2558, "VaariPerkele": 2506, 
    "Cleaned Son": 2442, "Mala_Praxis": 2435, "Pikkupouta": 2476, "Im Pro Loot": 2272, 
    "D0KY 0_0": 2221, "DF Pauley420": 2204, "I BELIEVE I": 2609, "Exhaust": 2153, 
    "3RD AGEE AXE": 2139, "Anti Mago": 2107, "Ax-Mafia": 2087, "Jay Muslim": 2084, 
    "leosbeljr1": 2077, "Riotu": 2014, "Burthorpe": 1939, "kgreer674": 1933, 
    "TigerOCD": 1875, "LazyByku": 1783, "IC Zexie": 1741, "ICOMclosedDR": 1722, 
    "Irie Vibes": 1717, "zZ_B4TM4N_Zz": 1711, "OfficerHoyt": 2370, "PkinTheSlaya": 1700, 
    "MR CORP": 1675, "Gabberboy15": 1646, "Snovelle": 1596, "IntoTheWildy": 1535, 
    "Pro Muslim1": 1400, "muzafar h": 1397, "Trankus1987": 1457, "BestRSN Ever": 7464, 
    "Jimjanjin": 6691, "80MG 0XYS": 3695, "Rok": 3535, "CAFECONSEM3N": 3372, 
    "aRealChuck": 2757, "Aria-03": 2529, "VoidShadow15": 2493, 
    "T4LK": 2349, "rag rag rag": 2329, "i am muuted": 2314, "Bismul": 2292, 
    "MVP_Gasss": 1967, "ICOM Mio": 1722, "EAST333": 1676, "miHoYo": 1598, 
    "Ghosty674": 1448, "IC Alex": 1349, "UrFavDaisy": 1329, "Dark-Zillaa": 1323, 
    "WC-MeuMarido": 1321, "An Old Rusty": 1308, "xC O B R Ax": 1264, "Random squid": 1242, 
    "SoloMF": 1205, "Got Plugz": 1167, "ItsBeen12": 1148, "Cruks": 1143, 
    "Real Taxmen": 1122, "Sr Kizerr": 1077, "Darks Daddy": 1065, "dead str": 1051, 
    "th3 g00s3": 1051, "Barry balzak": 1047, "Green L0G": 1038, "Ble55ings": 1032, 
    "MEGATRON P3": 1020, "99gm": 1014, "Rich Luke1": 998, "Full Run": 994, 
    "leper": 992, "PRECAUCION": 980, "Cute_MasterS": 954, "JorgeDuJungl": 918, 
    "IA Skynet": 896, "AstroBon3r": 892, "kingheltras": 887, "Irremediable": 876, 
    "Easth wall": 867, "AxiosBE": 846, "one rush man": 843, "Im Pro L00T": 835, 
    "LuuOfTheCats": 806, "Thooties": 799, "Punicher Dry": 747, "BiLuud": 745, 
    "ELOSO6": 745, "N4LK": 732, "noname9300": 727, "Dumpst3rBaby": 726, 
    "TURKISH HERO": 714, "ZottenDree": 703, "Rngis5hit": 699, "WC MR DARS": 680, 
    "SOYLAV3RGA": 669, "Bonds": 653, "Irish Narc": 617, "Famoose": 614, 
    "Co1onel": 607, "NH Sweat": 602, "GoyimDefense": 598, "KoreannJesus": 585, 
    "negatlv nld": 531, "sams wings": 527, "GreedyGTP61": 525, "Bloody Revs": 517, 
    "cowboy81": 514, "C0URTH0USE": 512, "AlcoLegion X": 494, "ziLe": 487, 
    "BONDI SNIPER": 482, "CYADADDY": 479, "FOKINLOCO": 454, "Crud": 451, 
    "spyer": 436, "T0NYY": 419, "K0NNY": 403, "OZANN": 398, 
    "WC_Pkalized": 394, "RS IF": 380, "S0000000O00S": 370, "Kristalnacht": 355, 
    "RiP_tldE5": 314, "Subtle_VnT": 279, "Tilburg": 257, "Fx Adam": 245, 
    "Pallywood": 239, "spider mass": 209, "SoChilly": 203, "meneer baard": 199, 
    "goe goan": 187, "Yonko RNG": 185, "MACCLOV1N": 184, "soada7x": 180, 
    "865": 177, "No MeRcY 007": 149, "T0 K": 142, "SchevenIngen": 99, 
    "iHypnosis": 90, "9duust gent": 80, "Burt Colucci": 74, "Irrem": 74, 
    "NameLocKcin": 69, "north wales": 62, "CarlosWilld": 61, "boltshooter": 59, 
    "CxxCxCx": 56, "3rdAgeDilly": 53, "Zaraphemos": 52, "VNZLA KILLA": 48, 
    "WC-VIC007": 39, "Glaubet": 36, "Schmetterlig": 34, "ICOM1": 30, 
    "GhostFace070": 26, "Leminhead": 24, "Get Mooned": 21, "E X I L E D": 20, 
    "Fake Taxmen": 20, "SakarSakir42": 20, "Sleutelclub": 20, "WC-Jesus": 18, 
    "TubeyMoua": 8, "SuttonH": 1, "1C0M": 0, "Chilly2": 0, "Clubbing": 0, 
    "CorreCayoPk": 0, "Kc99": 0, "LOTSOF3SUMS": 0, "Mark Dutroux": 0, 
    "Violate You": 0, "camelrucker": 0
}

def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            db = json.load(f)
            if "ignore_list" not in db:
                db["ignore_list"] = []
            return db
    return {"baselines": DEFAULT_BASELINES, "completed": [], "ignore_list": []}

def save_data(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_live_venenatis_kc(username):
    encoded_name = urllib.parse.quote(username)
    url = f"https://secure.runescape.com/m=hiscore_oldschool/index_lite.json?player={encoded_name}"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=4) as response:
            data = json.loads(response.read().decode())
            for activity in data.get("activities", []):
                if activity.get("name", "").lower() == "venenatis":
                    return max(0, activity.get("score", 0))
    except Exception:
        return None
    return 0

class Bot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)

    async def on_ready(self):
        print(f"Logged in as {self.user.name}")
        try:
            synced = await self.tree.sync()
            print(f"Synced {len(synced)} slash commands globally.")
        except Exception as e:
            print(f"Error syncing commands: {e}")

bot = Bot()

@bot.tree.command(name="track", description="Look up a specific player's exact live gains.")
@app_commands.describe(username="The exact OSRS username to look up")
async def track(interaction: discord.Interaction, username: str):
    try:
        await interaction.response.defer()
    except Exception:
        return
    
    username = username.strip()
    data = load_data()
    
    # Handle casing mismatches gracefully
    real_name = None
    for target in data["baselines"].keys():
        if target.lower() == username.lower():
            real_name = target
            break
            
    if not real_name:
        await interaction.followup.send(f"❌ `{username}` is not currently being tracked in the database. Use `/add` first.")
        return
        
    baseline_kc = data["baselines"][real_name]
    live_kc = get_live_venenatis_kc(real_name)
    
    if live_kc is None:
        await interaction.followup.send(f"⚠️ Could not pull highscore info for **{real_name}**. The Runescape API might be lagging.")
        return
        
    gained = live_kc - baseline_kc
    is_ignored = "Yes 🚫" if real_name.lower() in [n.lower() for n in data.get("ignore_list", [])] else "No"
    
    output = f"🔍 **PLAYER TRACKING REPORT: {real_name.upper()}**\n"
    output += "--------------------------------------------------\n"
    output += f"📈 Kills Gained: **+{gained} KC**\n"
    output += f"🏁 Starting Baseline: `{baseline_kc} KC`\n"
    output += f"⚔️ Current Live Score: `{live_kc} KC`\n"
    output += f"➖ On Ignore List: `{is_ignored}`"
    
    await interaction.followup.send(output)

@bot.tree.command(name="scan", description="Run live gains scan across all targets (skips ignored targets).")
async def scan(interaction: discord.Interaction):
    try:
        await interaction.response.defer()
    except Exception:
        return

    data = load_data()
    baselines = data["baselines"]
    completed = data["completed"]
    ignore_list = [name.lower() for name in data.get("ignore_list", [])]
    
    targets = {k: v for k, v in baselines.items() if k not in completed and k.lower() not in ignore_list}
    total_targets = len(targets)
    
    if total_targets == 0:
        await interaction.followup.send("⚠️ No active players left to track (all profiles are completed or ignored).")
        return

    status_msg = await interaction.followup.send(f"🔄 **Scan Initialization:** Starting run across `{total_targets}` profiles...")
    
    gains_text = []
    possible_rats = []
    current_index = 0
    last_update_time = time.time()
    
    for name, baseline_kc in targets.items():
        current_index += 1
        live_kc = get_live_venenatis_kc(name)
        
        if live_kc is not None:
            gained = live_kc - baseline_kc
            if gained < 50:
                possible_rats.append((name, gained))
            else:
                gains_text.append(f"⚔️ **{name.upper()}** gained +{gained} KC! ({baseline_kc} -> {live_kc})")
        else:
            possible_rats.append((name, 0))
            
        if time.time() - last_update_time > 4.5 or current_index == total_targets:
            try:
                await status_msg.edit(content=f"⏳ **Scanning Profiles...** `[{current_index}/{total_targets}]` processed.")
            except Exception:
                pass
            last_update_time = time.time()
            
        time.sleep(0.1)
        
    save_data({"baselines": baselines, "completed": completed, "ignore_list": data.get("ignore_list", [])})
    
    response_msg = "📊 **LIVE GAINS SCAN COMPLETED**\n"
    response_msg += f"Actively parsed `{total_targets}` accounts (ignored accounts skipped).\n\n"
    
    if gains_text:
        response_msg += "\n".join(gains_text) + "\n"
    else:
        response_msg += "😴 *No tracked players have gained active mid-tier kills yet.*\n"
        
    response_msg += "\n**🐀 Rats detected (< 50 Kills Gained):**\n"
    if possible_rats:
        possible_rats.sort(key=lambda x: x[1])
        for rat_name, kills in possible_rats[:25]:
            response_msg += f"❌ `{rat_name:<15}` -> Gained: **{kills} KC**\n"
        if len(possible_rats) > 25:
            response_msg += f"*...and {len(possible_rats) - 25} more low production profiles.*"
    else:
        response_msg += "🎉 *Zero rats found! Everyone is chipping away nicely.*"
        
    if len(response_msg) > 2000:
        for chunk in [response_msg[i:i+1900] for i in range(0, len(response_msg), 1900)]:
            await interaction.channel.send(chunk)
    else:
        await interaction.channel.send(response_msg)

@bot.tree.command(name="rat", description="Show players who have gained less than 20 kills.")
async def rat(interaction: discord.Interaction):
    try:
        await interaction.response.defer()
    except Exception:
        return
    
    data = load_data()
    baselines = data["baselines"]
    completed = data["completed"]
    ignore_list = [name.lower() for name in data.get("ignore_list", [])]
    
    status_msg = await interaction.followup.send("🔄 *Fetching current highscores to identify underperforming players...*")
    
    rats = []
    targets = {k: v for k, v in baselines.items() if k not in completed and k.lower() not in ignore_list}
    total = len(targets)
    current = 0
    last_update = time.time()
    
    for name, baseline_kc in targets.items():
        current += 1
        live_kc = get_live_venenatis_kc(name)
        
        if live_kc is not None:
            gained = live_kc - baseline_kc
            if gained < 20:
                rats.append((name, gained))
        else:
            rats.append((name, 0))
            
        if time.time() - last_update > 4.5:
            try:
                await status_msg.edit(content=f"⏳ *Checking highscores... [{current}/{total}] processed.*")
            except Exception:
                pass
            last_update = time.time()
            
        time.sleep(0.1)
        
    rats.sort(key=lambda x: x[1])
    
    output = "🐀 **PLAYERS WITH LESS THAN 20 KILLS GAINED** 🐀\n"
    output += f"Total underperformers found: `{len(rats)}` / `{total}` active targets.\n"
    output += "--------------------------------------------------\n"
    
    if rats:
        for name, gained in rats[:30]:
            output += f"❌ `{name:<15}` -> Gained: **{gained} KC**\n"
        if len(rats) > 30:
            output += f"*...and {len(rats) - 30} more profiles below 20 kills.*"
    else:
        output += "🎉 *Incredible! Absolutely zero rats found. Everyone has 20+ kills gained.*"
        
    await status_msg.edit(content=output)

@bot.tree.command(name="top10", description="Show the top 20 players with the most kills gained.")
async def top10(interaction: discord.Interaction):
    try:
        await interaction.response.defer()
    except Exception:
        return
    
    data = load_data()
    baselines = data["baselines"]
    completed = data["completed"]
    ignore_list = [name.lower() for name in data.get("ignore_list", [])]
    
    status_msg = await interaction.followup.send("🔄 *Fetching current highscores to pull top performers...*")
    
    leaderboard = []
    targets = {k: v for k, v in baselines.items() if k not in completed and k.lower() not in ignore_list}
    total = len(targets)
    current = 0
    last_update = time.time()
    
    for name, baseline_kc in targets.items():
        current += 1
        live_kc = get_live_venenatis_kc(name)
        
        if live_kc is not None:
            gained = live_kc - baseline_kc
            if gained > 0:
                leaderboard.append((name, gained, live_kc))
                
        if time.time() - last_update > 4.5:
            try:
                await status_msg.edit(content=f"⏳ *Checking highscores... [{current}/{total}] processed.*")
            except Exception:
                pass
            last_update = time.time()
            
        time.sleep(0.1)
        
    leaderboard.sort(key=lambda x: x[1], reverse=True)
    
    output = "🏆 **TOP 20 GREATEST KILL GAINS LEADERBOARD** 🏆\n"
    output += "--------------------------------------------------\n"
    
    if leaderboard:
        for idx, (name, gained, live) in enumerate(leaderboard[:20], 1):
            output += f"`#{idx:<2}` **{name}** -> Gained: **+{gained}** | Current Total: `{live} KC`\n"
    else:
        output += "😴 *No players have registered any kills above their starting baselines yet.*"
        
    await status_msg.edit(content=output)

@bot.tree.command(name="add", description="Add or sync a target player using their live baseline (Fixes name changes too).")
@app_commands.describe(username="The current OSRS name to start tracking or sync up")
async def add(interaction: discord.Interaction, username: str):
    try:
        await interaction.response.defer()
    except Exception:
        return
    username = username.strip()
    live_kc = get_live_venenatis_kc(username)
    
    data = load_data()
    if live_kc is not None:
        data["baselines"][username] = live_kc
        msg = f"✅ Added/Synced **{username}** with a live baseline of **{live_kc} KC**."
    else:
        data["baselines"][username] = 0
        msg = f"⚠️ **{username}** was not found on hiscores. Added tracking starting from **0 KC baseline**."
        
    if username in data["completed"]:
        data["completed"].remove(username)
        
    save_data(data)
    await interaction.followup.send(msg)

@bot.tree.command(name="remove", description="Completely drop a player from the tracker database.")
@app_commands.describe(username="The exact OSRS username to delete")
async def remove(interaction: discord.Interaction, username: str):
    username = username.strip()
    data = load_data()
    
    found = False
    if username in data["baselines"]:
        del data["baselines"][username]
        found = True
    else:
        for real_name in list(data["baselines"].keys()):
            if real_name.lower() == username.lower():
                del data["baselines"][real_name]
                found = True
                break
                
    if found:
        if username in data["completed"]:
            data["completed"].remove(username)
        normalized_ignore = [n.lower() for n in data["ignore_list"]]
        if username.lower() in normalized_ignore:
            idx = normalized_ignore.index(username.lower())
            data["ignore_list"].pop(idx)
            
        save_data(data)
        await interaction.response.send_message(f"🗑️ **{username}** has been completely removed from the tracking list.")
    else:
        await interaction.response.send_message(f"❌ Could not find a player named `{username}` in the tracking records.")

@bot.tree.command(name="ignore_add", description="Add an account to the ignore list to stop scanning them.")
@app_commands.describe(username="The exact RSN to ignore")
async def ignore_add(interaction: discord.Interaction, username: str):
    username = username.strip()
    data = load_data()
    
    if username.lower() not in [name.lower() for name in data["ignore_list"]]:
        data["ignore_list"].append(username)
        save_data(data)
        await interaction.response.send_message(f"🚫 **{username}** has been added to the ignore list and will be skipped during scans.")
    else:
        await interaction.response.send_message(f"ℹ️ **{username}** is already on the ignore list.")

@bot.tree.command(name="ignore_remove", description="Remove an account from the ignore list.")
@app_commands.describe(username="The exact RSN to un-ignore")
async def ignore_remove(interaction: discord.Interaction, username: str):
    username = username.strip()
    data = load_data()
    
    normalized_list = [name.lower() for name in data["ignore_list"]]
    if username.lower() in normalized_list:
        idx = normalized_list.index(username.lower())
        removed_name = data["ignore_list"].pop(idx)
        save_data(data)
        await interaction.response.send_message(f"✅ **{removed_name}** removed from the ignore list. They will now be scanned.")
    else:
        await interaction.response.send_message(f"❌ **{username}** was not found on the ignore list.")

@bot.tree.command(name="ignore_view", description="Show all accounts currently on the ignore list.")
async def ignore_view(interaction: discord.Interaction):
    data = load_data()
    ilist = data.get("ignore_list", [])
    if not ilist:
        await interaction.response.send_message("📝 The ignore list is currently empty.")
    else:
        fmt = ", ".join(f"`{name}`" for name in ilist)
        await interaction.response.send_message(f"🚫 **Currently Ignored Players:**\n{fmt}")

@bot.tree.command(name="reset_player", description="Reset a specific player's tracking baseline back to live.")
@app_commands.describe(username="The exact OSRS username to reset")
async def reset_player(interaction: discord.Interaction, username: str):
    try:
        await interaction.response.defer()
    except Exception:
        return
    username = username.strip()
    
    data = load_data()
    if username not in data["baselines"]:
        await interaction.followup.send(f"❌ `{username}` is not inside your database.")
        return
        
    live_kc = get_live_venenatis_kc(username)
    if live_kc is not None:
        data["baselines"][username] = live_kc
        if username in data["completed"]:
            data["completed"].remove(username)
        save_data(data)
        await interaction.followup.send(f"🔄 Reset successful. **{username}** baseline updated to live value: **{live_kc}**.")
    else:
        await interaction.followup.send(f"❌ Connection error: Could not load hiscores to reset `{username}`.")

# PASTE YOUR DISCORD TOKEN INSIDE THESE QUOTES BELOW!
BOT_TOKEN ="MTUyMTIyMTg4MzA1ODQ1ODgzNg.GnPlPj.PDPSA1l8URB7GsopkBD8Ji6R3wqwQLaDpn8biE"

if __name__ == "__main__":
    bot.run(BOT_TOKEN)
