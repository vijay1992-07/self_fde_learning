import asyncio 
import time


async def fetch_data_external(name:str, delay:int):
    print("starting fetch of data")
    await asyncio.sleep(delay)
    print(f"fetch of data completed {name}")
    return f"{name} data"

async def main():
    start_time = time.perf_counter()
    async with asyncio.TaskGroup() as group:
        task1 = group.create_task(fetch_data_external("user_profile", 2))
        task2 = group.create_task(fetch_data_external("database_query", 5))
    
    elapsed = time.perf_counter() - start_time
    print(f"\nResults: {task1.result()}, {task2.result()}")
    print(f"Total time taken: {elapsed:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())
