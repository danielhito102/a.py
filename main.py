hereimport logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Configura o logging para ver erros e informações no terminal
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Substitua "SEU_TOKEN_AQUI" pelo token que você recebeu do BotFather
TOKEN = "7769897626:AAHKORQsPJ5ogj-S7JvaTENW0Cy__qqOuAE"

# Esta função será chamada quando um usuário enviar /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Envia uma mensagem de boas-vindas quando o comando /start é executado."""
    # Pega o nome do usuário para uma mensagem mais pessoal
    user = update.effective_user
    mensagem_boas_vindas = f"Olá, {user.first_name}! Bem-vindo ao meu bot. Como posso ajudar?"
    
    # Envia a mensagem de volta para o mesmo chat
    await update.message.reply_text(mensagem_boas_vindas)

def main() -> None:
    """Inicia o bot e fica aguardando por comandos."""
    # Cria a aplicação do bot com o seu token
    application = Application.builder().token(TOKEN).build()

    # Registra o manipulador de comando para /start
    # Quando o bot receber /start, ele chamará a função start
    application.add_handler(CommandHandler("start", start))

    # Inicia o bot para que ele comece a "ouvir" as mensagens
    print("Bot iniciado! Pressione Ctrl+C para parar.")
    application.run_polling()

if __name__ == "__main__":
    main()
