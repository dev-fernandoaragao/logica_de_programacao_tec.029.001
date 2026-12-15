from datetime import datetime
import os


os.system("cls")
agora = datetime.now()
print(f"Data e hora atual: {agora.strftime("%d%m%Y %H:%M:%S")}")