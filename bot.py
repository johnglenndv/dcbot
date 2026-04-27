# by pan$i ==> guns.lol/x0202s
import discord
from discord.ext import commands 
import asyncio 
import os 
 
intents = discord.Intents.default() 
intents.message_content = True 
bot = commands.Bot(command_prefix='!', intents=intents, self_bot=True) 
@bot.event 
async def on_ready(): 
    print(f'ready') 
    
    try: 
        synced = await bot.tree.sync() 
        print(f"comandos slash sincronizados: {len(synced)}") 
    except Exception as e: 
        print(f"error synchronizing commands: {e}") 
     
     
@bot.tree.command(name='burat', description='spam the current channel') 
async def spam(interaction: discord.Interaction): 
    message = ( "# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣟⠛⠛⢻⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⡦⣄⣸⡦⠤⣿⣀⡴⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢈⡇⢀⣿⠀⠀⣹⣀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠷⠋⣸⠏⠉⣯⠈⠳⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡴⣯⠶⠶⣬⢦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠞⠁⠀⢸⢈⡃⢾⠀⠈⠓⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⢀⣀⣀⣤⡼⠁⠀⠀⠀⢸⢈⡁⢺⠀⠀⠀⠈⢳⣤⣄⣀⡀⠀⠀⠀⠀⠀⠀⠀ ⠀⢀⡤⠖⠚⣉⡥⠶⠛⢻⡗⢦⣄⣀⠀⢸⣀⣅⣻⠀⣀⣀⣤⠾⡗⠒⠶⢬⣍⠑⠲⠦⣄⠀⠀ ⣾⠉⠀⠀⡞⠁⠀⠀⠀⢸⣧⡛⠀⣷⠉⣟⠁⠀⢹⠋⢽⠁⢛⣦⡇⠀⠀⠀⠀⢹⠀⠀⠀⢱⡄ ⠙⢦⣀⠀⠈⠲⠤⣄⣀⡀⢣⠈⠉⠒⠒⠾⠶⠶⠿⠒⠚⠋⠉⡸⢁⣀⣠⡤⠖⠋⠀⢀⡤⠞⠀ ⠀⠀⠈⠉⠑⠒⠴⠤⣬⣍⣉⣉⣓⣒⠒⠒⠒⠒⠒⠒⢒⣊⣉⣉⣉⣭⡤⠤⠖⠒⠋⠉⠀⠀⠀rio adik sa marijuana report sa pdea ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠙⠫⠯⢭⡭⠭⠟⠛⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ------------------------------------------------------------------------------------------------.rio adik sa marijuana report sa pdea ---------------------------------------------------------------------------------------. - socials. DISCORD: olbap DISCORD TOKEN: MTEzNjI4NTQwMDE1NjA4MjM3Nw FACEBOOK(s): https://web.facebook.com/pakyu https://web.facebook.com/pakyu https://web.facebook.com/profile TWITTER/X: https://x.com/iyot INSTAGRAM: https://www.instagram.com/burat SPOTIFY: https://open.spotify.com/user/hahhha TIKTOK: https://www.tiktok.com/@iyot ------------------------------------------------------------------------------. # 999999999G KAPA??? # 9999999999UMIYAK KANA # FTPFTP999 # D0XXEDBY99SCARECR0WSONZZK! NICE ONE soy https://cdn.discordapp.com/attachments/1485556024848023592/1498183578725515336/5101CA68-0F9C-4D0F-93E2-B8B00068E36B.png?ex=69f03bb0&is=69eeea30&hm=47b60ada7c19907e24f630e4cbd15c978ab1ca7a11c8aaef857773e76b0bd453" 
                # replace this with your spam message 
            ) 
    await interaction.response.send_message("iniciando xd...", ephemeral=True) 
    for _ in range(10): 
        await interaction.followup.send(message) 
    await asyncio.sleep(0.1) 
 
bot.run("MTQ5ODMwNTQ3OTcwMzc5Mzc4NA.GqZpKL.pTt38WNFMOkjX__sYrOgS3-CqgVNYbnYhf27LQ") # put ur bot token between the quotation marks