import asyncio

import websockets
from pyexpat.errors import messages


async def client():
    url = "ws://localhost:8765" # Адрес WebSocket-сервера
    async with websockets.connect(url) as websocket: # Устанавливаем соединение с сервером
        message = "Привет, сервер!" # Сообщение, которое отправит клиент
        print(f"Отправка: {message}") #логируем отправленное сообщение в консоль.
        await websocket.send(message) # Асинхронно отправляем сообщение серверу

        response = await websocket.recv() # Асинхронно получаем ответ от сервера
        print(f"Ответ от сервера: {response}") # Логируем полученный ответ

asyncio.run(client())