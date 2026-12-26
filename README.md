# Nightly rate engine

Suggests a rate for each room type and night, and lists the reasons in plain words. It comes from a pricing engine used at the short-stay company I founded. Here it runs on a made-up hotel with invented numbers.

## How it works

`engine.py` takes the room type, the night, the rooms already sold and the days left, then applies in order:

1. The base rate of the room type.
2. A weekday factor, for example Friday +12%.
3. The booking pace: rooms sold now against what is usual this many days before arrival.
4. A discount in the last 3 days, only if sales are behind.
5. The floor and the ceiling.

The floor is applied after every discount, so the rate never goes below it. It suggests a rate and does not publish it anywhere. It does not look at events or at other hotels.

## Results

From `results/01-30-days.txt`: 30 nights, 3 room types, 88 rates and 2 cases with no room left. One rate was held at the floor and two at the ceiling.

```
2026-05-05  (1 day left)
  double  110 euros | Tuesday: -6%; 7 of 10 doubles sold, behind usual: -5%; 1 day left and behind usual: -7%; held at the floor of 110 euros
```

## Run it

You need Python 3.9 or newer. There is nothing else to install.

```
python3 make_data.py
python3 run.py
python3 test_engine.py
```

## Who did what

I chose the problem, set the rules and decided how to check the result. The Python was written with AI coding tools.
