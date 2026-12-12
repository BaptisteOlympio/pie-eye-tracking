import argparse
import asyncio
import sys

import cv2
import numpy as np
import zmq
import zmq.asyncio

# On récupère les arguments

parser = argparse.ArgumentParser()
parser.add_argument("--ip", type=str)
parser.add_argument("--port", type=str)
args = parser.parse_args()

ip = args.ip
port = args.port
uri = f"tcp://{ip}:{port}"

latest_frame = None

context = zmq.asyncio.Context()
socket = context.socket(zmq.SUB)
socket.setsockopt(zmq.SUBSCRIBE, b"")
socket.setsockopt(zmq.RCVHWM, 1)
socket.setsockopt(zmq.LINGER, 0)
socket.connect(uri)


async def _recv_multipart_async(socket):
    """Yield multipart messages from an async zmq socket."""
    while True:
        try:
            parts = await socket.recv_multipart()
        except Exception:  # noqa: BLE001 -- intentional: keep worker loop alive on any error
            # Socket closed or interrupted
            return
        yield parts


async def recv_msg():
    global latest_frame
    async for parts in _recv_multipart_async(socket=socket):
        if not parts or len(parts) != 3:
            # malformed message, skip
            continue
        dtype_b, shape_b, data_b = parts
        dtype = np.dtype(dtype_b.decode())
        shape = tuple(map(int, shape_b.decode().strip("()").split(",")))
        arr = np.frombuffer(data_b, dtype=dtype).reshape(shape)
        latest_frame = arr


async def display_loop():
    while True:
        if latest_frame is not None:
            cv2.imshow("test", latest_frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            sys.exit(0)
            break

        await asyncio.sleep(0.01)  # yield to the event loop


async def main():
    # Run both tasks concurrently
    await asyncio.gather(
        recv_msg(),
        display_loop(),
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        cv2.destroyAllWindows()
