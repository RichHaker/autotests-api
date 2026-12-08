import asyncio

import websockets
from websockets import ServerConnection


async def echo(websocket: ServerConnection): #это объект соединения с клиентом
    async for message in websocket: # Асинхронно обрабатываем входящие сообщения
        print(f"Получено сообщение: {message}") # Логируем полученное сообщение
        response = f"Сервер получил: {message}" # Формируем ответное сообщение
        await websocket.send(response) # Отправляем ответ клиенту


async def main():
    server = await websockets.serve(echo, "localhost", 8765) # Запускаем сервер
    print("WebSockett сервер запущен на ws://localhost:8765") # Выводим сообщение о запуске
    await server.wait_closed() # Ожидаем закрытия сервера (обычно он работает вечно)


asyncio.run(main())