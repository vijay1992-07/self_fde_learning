import time
def fetch_data_external(data:str, delay:int):
    print(f"fetch extenal data for {data}")
    time.sleep(delay)
    print(f"fetch extenal data for {data} is complete")
    return data

def main():
    start_time = time.perf_counter()
    fetch_data_external("user_profile", 2)
    fetch_data_external("dataBase_query", 5)
    elapsed = time.perf_counter() - start_time
    print(f"Total time taken: {elapsed:.2f} seconds")

if __name__ == "__main__":
    main()