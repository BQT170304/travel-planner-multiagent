from __future__ import annotations

from typing import Union

import uvicorn
from fastapi import FastAPI
from logger import get_logger

logger_service = get_logger(__name__)
app = FastAPI()


@app.get('/')
def read_root():
    return {'Hello': 'World'}


@app.get('/items/{item_id}')
def read_item(item_id: int, q: Union[str, None] = None):
    return {'item_id': item_id, 'q': q}


def main() -> None:
    logger_service.info('Hello from fastapi-app!')
    uvicorn.run(app, host='0.0.0.0', port=8000)

if __name__ == '__main__':
    main()
