# Universals API Wrapper
Current todos~

### v?.?.? -
- Handle API rate limit better. (25rq/second)?
    - Query'd 500+ items and no failed returns outside of normal 404.
    - Count requests and timestamp first to last and then sleep the remainder of the second?


- An item field filtering for API query in functions.
    - Consider `yarl` per @AbstractUmbra -> https://pypi.org/project/yarl/


### Bugs
- `get_aggregated_data()` always raises `KeyError`, it checks for `"result"` and the API returns `"results"`.
- Can't fetch HQ and NQ together. `hq=0/1` is always sent and `item_quality` defaults to `"NQ"`, the API returns both when `hq` is left out.
