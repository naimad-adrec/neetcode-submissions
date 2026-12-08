class TimeMap:

    def __init__(self):
        self.key_to_ts_and_val = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_to_ts_and_val[key].append((timestamp, value))
        return
        

    def get(self, key: str, timestamp: int) -> str:   
        result = ''
        ts_val_pairs = self.key_to_ts_and_val[key]
        
        left = 0
        right = len(ts_val_pairs) - 1
        while left <= right:
            mid = (left + right) // 2

            ts = ts_val_pairs[mid][0]
            val = ts_val_pairs[mid][1]

            if ts <= timestamp:
                result = val
                left = mid + 1
            elif ts > timestamp:
                right = mid - 1
            else:
                return val
        
        return result

