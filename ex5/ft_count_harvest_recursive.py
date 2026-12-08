def ft_count_harvest_helper(current, total) -> None:
    if current > total:
        print("Harvest time!")
        return
    print(f"Day {current}")
    ft_count_harvest_helper(current + 1, total)


def ft_count_harvest_recursive() -> None:
    n = int(input("Days until harvest: "))
    ft_count_harvest_helper(1, n)
