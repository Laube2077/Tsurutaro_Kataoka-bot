# main.py (最終完成版)
import discord
from discord.ext import tasks
import datetime
import os
import random
import asyncio
from flask import Flask
from threading import Thread

# -------------------------------------------------------------
# STEP 1: Webサーバーの準備 (こちらを主役にする)
# -------------------------------------------------------------
app = Flask('')


@app.route('/')
def home():
    return "Tsurutaro bot is alive."


# -------------------------------------------------------------
# STEP 2: Discordボットの準備 (こちらを裏方で動かす)
# -------------------------------------------------------------
BOT_TOKEN = os.environ['DISCORD_BOT_TOKEN']
TARGET_CHANNEL_ID = int(os.environ['TARGET_CHANNEL_ID'])
GUILD_ID = int(os.environ['GUILD_ID'])

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = discord.Client(intents=intents)
tree = discord.app_commands.CommandTree(bot)

# (ここから下のボットの具体的な処理内容は、今までと全く同じです)

meigen_list = [
    """心が貧しいと、
人を責めたくなる。

心が卑しいと、
人の欠点ばかり
見えてくる。

心豊かになると、
人のいいところが
見えてくる。""", """良く働いたものは
良く寝れる、

良く生きた者は
良く死ねる""", """食べ物にしても
情報にしても、

いらないものを
とらないということは

僕の中では
大切なことです。

そうしないと絵も
無駄な線が多くなる。

作品の中で
無駄なものを
無くしたいんですね。

自分自身の生活から
律していかないと
それは絶対に
表現できないと
思うんですよ""", """「好きなだけでは
食っていけないよ」って
よく言われましたが、

好きな気持に
正直に従ってきて
私は良かったなと
思っています""", """隣の家の玄関先に
赤い花が咲いているのが
目に止まりました。

誰が見ているわけでも、
誰に見せようとしている
わけでもないだろうに、

花は凛と咲いて、
自分の生を全うしている。

すごい、すごい、すごい。
花って、なんてすごいんだ！

このときぼくは、
生まれて初めて

「花の存在のすばらしさ」
に気付かれました。

もう身動きが
取れなくなるほどに。

こういう生き方
じゃないのか。

生きるとは、こういうこと
じゃないのか。

胸がグーッと
熱くなりましたね。""", """若くても
人の褒め称えが
できる人は、
人の上に立てる。""", """「好き」っていうのが、
私はやっぱり一番大事な
ものだと思う。""", """くよくよ悩むのは、
全然構わない。

悩むのはよい方向へ
変われるチャンスだと
思うから。

でも、悩みをいつまでも
引きずってはいけない。

とことん悩んだら、
行動に移す。

これだと思ったら、
突き進んで、
掘り下げていく。

道はその先に
きっとひらけていく
んじゃないかな。""", "心の声に素直に従い\nチャンスを呼び込む", """順風満帆に
見えるかもしれないが、

本気で俳優に
取り組むためには

「心と体をリセット
しなければならない」
と思っていた""", """自分の魂の声、
「腹の主の声」
に耳を傾け、

率直に従えば道は開ける""", "人生にリハーサルはない。\n全てが本番。", """お笑いも、役者も、
絵も、ヨーガも、

尊敬する人を見て、
モノマネから入ります。""", """常に求めているのは、
魂が歓喜している状態。

それ以外のことは
したくない。""", "夢の到達点を決めて\n目前の今を楽しむ", """自分のなかから
出てくるものを
表現したくなった。

その手段として
選んだのが絵だった""", """『ヨーガは苦行だろう』
とまわりから
言われるけれど、

私にとっては快楽の時間。

これからも楽しみながら、
１日１日進化し続けたい""", """役は自分の生きざまに
ついてくる。

７０代になったとき、
人生が滲み出る
面白い役者でいたい！""", """人生はこれから！

努力を積み重ねて
２０年後も輝いていたい！""", """考えて
好きになる
のではない。

ふっと心とらわれて、
心のおもむくまま、

「腹の主」
の命ずるまま、

一所懸命である姿が
ここにある。""", """「老化」ではなく「進化」

「やればできる」と
誰よりも自分を信じている""", """精神世界と
肉体を持って生きる
現実社会の両方を、
きちんと保って生きていく。

陰と陽のバランスですね。""", """「人から幸せに見える」
が基準だと虚しいですね。

それは嘘だから。

本来、１００人が１００人
自分の魂が歓喜する状態を
求めていたら

１００通りの生き方や
喜びがあるはずなんです。""", """くよくよ悩んでいる
時間はない。

魂が納得できる
生き方をしたい。"""
]


def get_help_message():
    embed = discord.Embed(title="ようこそ！片岡鶴太郎BOTです",
                          description="このボットは片岡鶴太郎さんのストイックな一日をサポートします。",
                          color=discord.Color.gold())
    embed.add_field(name="【主な機能】",
                    value="""
    **1. 定時通知**
    一日の節目となる時間に、鶴ちゃんの活動を指定されたチャンネルでお知らせします。
    （通知時刻: 23:00, 5:00, 5:30, 8:00, 8:30, 18:00, 19:00）

    **2. 時間確認 & 名言**
    指定されたチャンネルで、「時間」などのキーワードや、それ以外の言葉に反応します。

    **3. 画像表示**
    `/image` コマンドで、「鶴ちゃんの一日」のスケジュール画像をいつでも確認できます。

    **4. ヘルプ**
    このメッセージは `/help` コマンドでいつでも確認できます。
    """,
                    inline=False)
    embed.set_footer(text="さあ、あなたも鶴ちゃんのような一日を。")
    return embed


def get_current_schedule(now):
    hour = now.hour
    minute = now.minute

    if hour == 23 or hour == 0:
        return "起床して、鼻うがいや発声練習を始めてる時間"
    elif 1 <= hour <= 4:
        return "ヨガを始めてる時間"
    elif hour == 5 and minute < 30:
        return "瞑想を始めてる時間"
    elif (hour == 5 and minute >= 30) or (6 <= hour <= 7):
        return "朝食の時間"
    elif hour == 8:
        return "瞑想と身支度を始めてる時間"
    elif 9 <= hour <= 17:
        return "仕事の時間"
    elif hour == 18 and minute < 30:
        return "寝支度を始めてる時間"
    else:  # 18:30以降22:59まで
        return "寝てる時間"


@bot.event
async def on_ready():
    print(f'{bot.user}としてログインしました')
    await tree.sync(guild=discord.Object(id=GUILD_ID))
    specific_time_notice.start()


@bot.event
async def on_member_join(member):
    try:
        embed = get_help_message()
        image = discord.File("day.jpeg", filename="day.jpeg")
        await member.send(embed=embed)
        await member.send(file=image)
    except discord.Forbidden:
        print(f"{member.name}へのDM送信に失敗しました。")
    except FileNotFoundError:
        print("`day.jpeg` が見つかりません。画像をアップロードしてください。")


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.channel.id != TARGET_CHANNEL_ID:
        return
    if message.content.startswith('/'):
        return
    keywords = ["今何時", "いまなんじ", "なんじ", "時間"]
    if any(keyword in message.content.lower() for keyword in keywords):
        jst = datetime.timezone(datetime.timedelta(hours=9))
        now = datetime.datetime.now(jst)
        schedule = get_current_schedule(now)
        reply = f"いまは{now.hour}時{now.minute}分だよ。片岡鶴太郎は{schedule}だよ。"
        await message.channel.send(reply)
        return
    random_meigen = random.choice(meigen_list)
    await message.channel.send(random_meigen)


@tree.command(name="help",
              description="ボットの使い方を表示します。",
              guild=discord.Object(id=GUILD_ID))
async def help_command(interaction: discord.Interaction):
    embed = get_help_message()
    try:
        image = discord.File("day.jpeg", filename="day.jpeg")
        await interaction.response.send_message(embed=embed,
                                                file=image,
                                                ephemeral=True)
    except FileNotFoundError:
        await interaction.response.send_message(embed=embed, ephemeral=True)
        await interaction.followup.send("（画像ファイル `day.jpeg` が見つかりませんでした）",
                                        ephemeral=True)


@tree.command(name="time",
              description="現在の時刻と片岡鶴太郎の活動内容を返します。",
              guild=discord.Object(id=GUILD_ID))
async def time_command(interaction: discord.Interaction):
    jst = datetime.timezone(datetime.timedelta(hours=9))
    now = datetime.datetime.now(jst)
    schedule = get_current_schedule(now)
    reply = f"いまは{now.hour}時{now.minute}分だよ。片岡鶴太郎は{schedule}だよ。"
    await interaction.response.send_message(reply)


@tree.command(name="image",
              description="「鶴ちゃんの一日」の画像を送信します。",
              guild=discord.Object(id=GUILD_ID))
async def image_command(interaction: discord.Interaction):
    try:
        image = discord.File("day.jpeg", filename="day.jpeg")
        await interaction.response.send_message(file=image)
    except FileNotFoundError:
        await interaction.response.send_message(
            "エラー: 画像ファイル `day.jpeg` が見つかりません。", ephemeral=True)


@tasks.loop(minutes=1)
async def specific_time_notice():
    jst = datetime.timezone(datetime.timedelta(hours=9))
    now = datetime.datetime.now(jst)
    hour = now.hour
    minute = now.minute
    message = ""
    if hour == 23 and minute == 0:
        message = f"もう23時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 5 and minute == 0:
        message = f"もう5時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 5 and minute == 30:
        message = f"もう5時半だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 8 and minute == 0:
        message = f"もう8時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 8 and minute == 30:
        message = f"もう8時半だよ。鶴太郎さんの瞑想と身支度はまだ続いてるよ。"
    elif hour == 18 and minute == 0:
        message = f"もう18時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 19 and minute == 0:
        message = f"もう19時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    if message:
        channel = bot.get_channel(TARGET_CHANNEL_ID)
        if channel:
            await channel.send(message)


# -------------------------------------------------------------
# STEP 3: ボットとWebサーバーを同時に起動する
# -------------------------------------------------------------
def run_bot():
    # discord.pyは非同期処理なので、専用のイベントループで動かす
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(bot.start(BOT_TOKEN))


# ボットを裏方のスレッドで起動
bot_thread = Thread(target=run_bot)
bot_thread.start()

# こちらがメインの処理。Webサーバーを起動
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
