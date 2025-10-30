# main.py
import discord
from discord.ext import tasks
import datetime
import os
import random
from flask import Flask
from threading import Thread
import time  # ← この行を追加

# --- Webサーバー（生存確認）機能 ---
app = Flask('')


@app.route('/')
def home():
    return "Tsurutaro bot is alive."


def run():
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)


def keep_alive():
    t = Thread(target=run)
    t.start()


# --- Replit/RenderのSecretsから情報を読み込み ---
BOT_TOKEN = os.environ['DISCORD_BOT_TOKEN']
TARGET_CHANNEL_ID = int(os.environ['TARGET_CHANNEL_ID'])
GUILD_ID = int(os.environ['GUILD_ID'])

# --- ボットの基本設定 ---
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = discord.Client(intents=intents)
tree = discord.app_commands.CommandTree(bot)

# --- 片岡鶴太郎の名言リスト (新しい24個) ---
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
に気付かされました。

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
掘り下げる。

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


# --- ヘルプメッセージの内容を定義 ---
def get_help_message():
    embed = discord.Embed(title="ようこそ！片岡鶴太郎BOTです",
                          description="このボットは皆さんの一日をサポートし、時報の役割も兼ねています。",
                          color=discord.Color.gold())
    embed.add_field(name="【主な機能】",
                    value="""
    **1. 定時通知**
    片岡鶴太郎さんが何らかの活動を始める時間、時刻と活動内容をこのサーバーでお知らせします。

    **2. 時間確認**
    `/time` コマンドや、「いま何時？」「時間」といったメッセージで、現在の時刻と片岡鶴太郎さんの活動を確認できます。

    **3. 画像表示**
    `/image` コマンドで、「鶴ちゃんの一日」のスケジュール画像をいつでも確認できます。

    **4. 鶴ちゃんの教え**
    上記のコマンド以外の言葉を話しかけると、片岡鶴太郎さんが名言をランダムで一つ授けてくれます。

    **5. ヘルプ**
    このメッセージは `/help` コマンドでいつでも確認できます。
    """,
                    inline=False)
    embed.set_footer(text="さあ、あなたも片岡鶴太郎さんのような一日を。")
    return embed


# --- 現在のスケジュールを判定する関数 ---
def get_current_schedule(now):
    hour = now.hour
    minute = now.minute

    if hour == 23 or hour == 0:
        return "起きて鼻うがいとか発声練習を始めてる時間"
    elif 1 <= hour <= 4:
        return "ヨガを始めてる時間"
    elif hour == 5 and minute < 30:
        return "瞑想を始めてる時間"
    elif (hour == 5 and minute >= 30) or (6 <= hour <= 7):
        return "朝食の時間"
    elif hour == 8 and minute < 30:
        return "身支度しながら瞑想始めてる時間"
    elif (hour == 8 and minute >= 30) or (9 <= hour <= 17):
        return "仕事の時間"
    elif hour == 18:
        return "寝支度を始めてる時間"
    else:  # 19:00以降22:59まで
        return "寝てる時間"


# --- 定時通知タスク（1分ごとにチェック） ---
@tasks.loop(minutes=1)
async def specific_time_notice():
    jst = datetime.timezone(datetime.timedelta(hours=9))
    now = datetime.datetime.now(jst)
    hour = now.hour
    minute = now.minute

    message = ""  # 送信するメッセージを初期化

    # 指定された時刻になったかチェック
    if hour == 23 and minute == 0:
        message = f"もう23時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 1 and minute == 0:
        message = f"もう1時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 5 and minute == 0:
        message = f"もう5時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 5 and minute == 30:
        message = f"もう5時半だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 8 and minute == 0:
        message = f"もう8時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 8 and minute == 30:
        message = f"もう8時半だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 18 and minute == 0:
        message = f"もう18時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"
    elif hour == 19 and minute == 0:
        message = f"もう19時だよ。片岡鶴太郎は{get_current_schedule(now)}だよ。"

    # メッセージがあれば送信
    if message:
        channel = bot.get_channel(TARGET_CHANNEL_ID)
        if channel:
            await channel.send(message)


# --- ボット起動時の処理 ---
@bot.event
async def on_ready():
    print(f'{bot.user}としてログインしました')
    await tree.sync(guild=discord.Object(id=GUILD_ID))
    # (★★★ここを修正しました★★★)
    specific_time_notice.start()


# --- 新規メンバー参加時の処理 ---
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
        print("片岡鶴太郎の一日が見つかりません。画像をアップロードしてください。")


# --- メッセージ受信時の処理 ---
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # (★★★ここが変更点★★★)
    # 指定されたチャンネル以外からのメッセージは、ここで処理を終了させる
    if message.channel.id != TARGET_CHANNEL_ID:
        return

    # スラッシュコマンドは無視
    if message.content.startswith('/'):
        return

    keywords = ["今何時", "いまなんじ", "なんじ", "時間", "時刻"]
    if any(keyword in message.content.lower() for keyword in keywords):
        jst = datetime.timezone(datetime.timedelta(hours=9))
        now = datetime.datetime.now(jst)
        schedule = get_current_schedule(now)
        reply = f"いまは{now.hour}時{now.minute}分だよ。片岡鶴太郎はもう{schedule}だよ。"
        await message.channel.send(reply)
        return

    random_meigen = random.choice(meigen_list)
    await message.channel.send(random_meigen)


# --- スラッシュコマンドの定義 ---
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
    reply = f"いまは{now.hour}時{now.minute}分だよ。片岡鶴太郎はもう{schedule}だよ。"
    await interaction.response.send_message(reply)


@tree.command(name="image",
              description="「鶴ちゃんの一日」の画像を送信します。",
              guild=discord.Object(id=GUILD_ID))
async def image_command(interaction: discord.Interaction):
    try:
        image = discord.File("day.jpeg", filename="day.jpeg")
        await interaction.response.send_message(file=image, ephemeral=True)
    except FileNotFoundError:
        await interaction.response.send_message(
            "エラー: 画像ファイル `day.jpeg` が見つかりません。", ephemeral=True)


# --- ボットの起動 ---

keep_alive()  # Webサーバーを起動

time.sleep(5)  # ← この行を追加
bot.run(BOT_TOKEN)
