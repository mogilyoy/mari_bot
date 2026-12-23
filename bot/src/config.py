from dotenv import load_dotenv
import os


token = os.getenv('BOT_TOKEN')
paymaster_token = os.getenv('PAYMASTER_TOKEN')
db_pwd = os.getenv('POSTGRES_PASSWORD')
youkassa_secret_key = os.getenv('YOUKASSA_TOKEN')

payment_amount = 100000

