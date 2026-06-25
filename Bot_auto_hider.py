import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]  # អាន​ពី Railway, មិន​ដាក់​ក្នុង​កូដ

async def delete_service_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if msg and (msg.new_chat_members or msg.left_chat_member):
        try:
            await context.bot.delete_message(
                chat_id=msg.chat_id,
                message_id=msg.message_id
            )
        except Exception as e:
            print(f"Could not delete: {e}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(
        filters.StatusUpdate.NEW_CHAT_MEMBERS | filters.StatusUpdate.LEFT_CHAT_MEMBER,
        delete_service_messages
    ))
    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
