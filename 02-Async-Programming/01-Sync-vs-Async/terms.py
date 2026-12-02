import asyncio
import time


# synchronous function (one by one execute)
def sync_function(test_param : str)->str:
    print("This is a synchronous function")

    time.sleep(0.1)
    return f"Sync Result :{test_param}"
    
# Asynchronous
async def main():
    # sync_result = sync_function("Test")
    # print(sync_result)

    loop = asyncio.get_running_loop()
    future = loop.create_future()
    print(f"Empty Future:{future}")

    future.set_result("Future Result : Test")
    future_result = await future
    print(future_result)

if __name__== "__main__":
    asyncio.run(main())