
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
import openpyxl
from aiogram.types import Message, FSInputFile

from config import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher()


name = ''


@dp.message(CommandStart())
async def start(message: types.Message):
    global name
    name = ''
    await message.answer('Введите Фамилию, Имя. Пример: Карпов Илья')

@dp.message()
async def get_name(message: types.Message):
    global name
    name = message.text.strip().lower()
    book = openpyxl.open('stat.xlsx', read_only=True)
    sheet = book.active
    name_found = False
    for row in range(1, sheet.max_row + 1):
        temp = sheet.cell(row=row, column=1).value
        if temp and name.lower().strip() == str(temp).strip().lower():
            prc = sheet.cell(row=row, column=2).value
            await message.answer(f'📊Твой процент посещаемости - {prc}')
            #photo = FSInputFile(f'{row}.jpg')
            #await message.answer_photo(photo)
            name_found = True
            break
    if not name_found:
        await message.answer('❌Неправильно введено имя')
    book.close()


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")