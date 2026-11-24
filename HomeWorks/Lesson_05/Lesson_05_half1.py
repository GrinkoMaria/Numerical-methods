import timeit
import matplotlib.pyplot as plt

if __name__ == "__main__":
    n_values = [100, 1000, 10000, 100000]
    target = -1

    t_list, t_set, t_dict = [], [], []

    print("n\t\tlist\t\tset\t\tdict")
    print("-" * 50)

    for n in n_values:
        data_list = list(range(n))
        data_set = set(range(n))
        data_dict = {i: i for i in range(n)}

        tl = min(timeit.repeat("target in data_list", globals=locals(), number=1000, repeat=5)) * 1000
        ts = min(timeit.repeat("target in data_set", globals=locals(), number=1000, repeat=5)) * 1000
        td = min(timeit.repeat("target in data_dict", globals=locals(), number=1000, repeat=5)) * 1000

        t_list.append(tl)
        t_set.append(ts)
        t_dict.append(td)

        print(f"{n:<8}\t{tl:<8.2f}\t{ts:<8.2f}\t{td:<8.2f}")

    plt.plot(n_values, t_list, 'ro-', label='list')
    plt.plot(n_values, t_set, 'bs-', label='set')
    plt.plot(n_values, t_dict, 'g^-', label='dict')

    plt.xscale('log')
    plt.yscale('log')
    plt.grid(True)
    plt.legend()
    plt.savefig("hw1_search.png", dpi=150, bbox_inches="tight")
    plt.show()