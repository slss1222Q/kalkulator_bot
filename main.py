import logging
import math
import re
from aiogram import Bot, Dispatcher, executor, types

# Logging sozlamalari
logging.basicConfig(level=logging.INFO)

API_TOKEN = "token_qoy" 
bot = Bot(token=API_TOKEN, parse_mode=types.ParseMode.MARKDOWN)
dp = Dispatcher(bot)


ALLOWED_FUNCTIONS = {
    'sqrt': math.sqrt,
    'ildiz': math.sqrt,
    'sin': math.sin,
    'cos': math.cos,
    'tan': math.tan,
    'pi': math.pi,
    'pow': pow,
    'abs': abs
}

def smart_calculator(expression: str) -> str:
    """Matnli ifodani tozalaydi va xavfsiz hisoblaydi"""
    
    expr = expression.replace('×', '*').replace('÷', '/').replace('^', '**')
    expr = expr.lower().strip()
    
   
    expr = re.sub(r'√\s*(\d+(\.\d+)?)', r'sqrt(\1)', expr)
    
  
    if not re.match(r'^[0-9\+\-\*\/\(\)\.\,\s_a-z√]+$', expr):
        return "❌ *Xatolik:* Ifodada taqiqlangan belgilar mavjud!"

    try:
        
        compiled_code = compile(expr, '<string>', 'eval')
        for name in compiled_code.co_names:
            if name not in ALLOWED_FUNCTIONS:
                return f"❌ *Xatolik:* `{name}` amali qo'llab-quvvatlanmaydi!"
        
       
        result = eval(compiled_code, {"__builtins__": None}, ALLOWED_FUNCTIONS)
        
       
        if isinstance(result, float) and result.is_integer():
            result = int(result)
            
        return f"📊 *Misol:* `{expression}`\n✅ *Natija:* `{result}`"
        
    except ZeroDivisionError:
        return "❌ *Xatolik:* Sonni nolga (0) bo'lish mumkin emas!"
    except ValueError:
        return "❌ *Xatolik:* Manfiy sondan ildiz chiqarib bo'lmaydi yoki matematik xato!"
    except Exception:
        return "❌ *Xatolik:* Misol noto'g'ri yozilgan. Qavslar va amallarni tekshiring!"



@dp.message_handler(commands=['start', 'help'])
async def send_welcome(message: types.Message):
    welcome_text = (
        "👋 *Kalkulyator botga xush kelibsiz!*\n\n"
        "Menga istalgan matematik ifodani yuboring, men uni **bittada** hisoblab beraman.\n\n"
        "💡 *Misollar:* \n"
        "• `2 + 2 * 2`\n"
        "• `(15 + 5) / 4 ^ 2`\n"
        "• `ildiz(16) + 10`  (yoki `√16 + 10`)\n"
        "• `ildiz(9) * sin(pi/2)`\n\n"
        "✍️ Misolni oddiy matn ko'rinishida yuborishingiz mumkin!"
    )
    await message.reply(welcome_text)

@dp.message_handler()
async def calculate_message(message: types.Message):
    
    response = smart_calculator(message.text)
    await message.reply(response)

if __name__ == '__main__':
    print("🚀 botingiz ishda MIRONSHOKH xizmatda")
    executor.start_polling(dp, skip_updates=True)
