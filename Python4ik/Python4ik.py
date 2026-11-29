import os
import disnake
from disnake.ext import commands

bot=commands.Bot(command_prefix='!',help_command=None,intents=disnake.Intents.all())

CENSURED_WORDS=['fook','лох','fuking']

TOKEN= os.getenv('DISCORD_TOKEN')

@bot.event
async def on_ready():
    print(f'Бот {bot.user} готов к работе')

@bot.event
async def on_member_join(member):
    role = disnake.utils.get(member.guild.roles,id=1576285721051013220)
    channel = member.guild.system_channel

    embed = disnake.Embed(
         title='Новый участиник!',
         description=f'{member.name}#{member.discriminator}',
         color=0x5a49b8
     )
    await member.add_roles(role)
    await channel.send(embed=embed)


@bot.event
async def on_message(message):
    await bot.process_commands(message)
    for content in message.content.split():
        for censored_word in CENSURED_WORDS:
            if content.lower() == censored_word :
                await message.delete()
                await message.channel.send(f'{message.author.mention} так писать плохо!')

@bot.command()
async def hello(ctx):
    await ctx.send('Hello!')

@bot.command()
@commands.has_permissions(kick_members=True ,administrator=True)
async def kick(ctx,member:disnake.Member,*,reason='Нарушение правил сообщества'):
    await ctx.send(f'Админестратор{ctx.author.mention}исключил пользователя{member.mention}')
    await member.kick(reason=reason)

@bot.event
async def on_command_error(ctx,error):
    if isinstance(error,commands.MissingPermissions):
        await ctx.send(f'{ctx.author},у вас недостаточно прав для этой команды!')
    


bot.run(TOKEN)