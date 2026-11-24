import timeit
import tracemalloc
import matplotlib.pyplot as plt

if __name__ == "__main__":
    N_values = [50_000, 200_000, 800_000]

    code_append = "out = []\nfor i in range(N): out.append(i*i)"
    code_comp = "out = [i*i for i in range(N)]"
    code_map = "out = list(map(lambda i: i*i, range(N)))"

    t_append, t_comp, t_map = [], [], []
    m_append, m_comp, m_map = [], [], []

    for N in N_values:
        t_append.append(min(timeit.repeat(code_append, globals={"N": N}, number=1, repeat=5)) * 1000)
        t_comp.append(min(timeit.repeat(code_comp, globals={"N": N}, number=1, repeat=5)) * 1000)
        t_map.append(min(timeit.repeat(code_map, globals={"N": N}, number=1, repeat=5)) * 1000)

        tracemalloc.start()
        exec(code_append, {"N": N})
        m_append.append(tracemalloc.get_traced_memory()[1] / 1024 / 1024)
        tracemalloc.stop()

        tracemalloc.start()
        exec(code_comp, {"N": N})
        m_comp.append(tracemalloc.get_traced_memory()[1] / 1024 / 1024)
        tracemalloc.stop()

        tracemalloc.start()
        exec(code_map, {"N": N})
        m_map.append(tracemalloc.get_traced_memory()[1] / 1024 / 1024)
        tracemalloc.stop()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    ax1.plot(N_values, t_append, 'o-', label='append')
    ax1.plot(N_values, t_comp, 's-', label='comprehension')
    ax1.plot(N_values, t_map, '^-', label='map')
    ax1.legend()
    ax1.grid(True)
    ax1.set_title("Время (мс)")

    x = range(3)
    ax2.bar([i - 0.2 for i in x], m_append, width=0.2, label='append')
    ax2.bar([i for i in x], m_comp, width=0.2, label='comprehension')
    ax2.bar([i + 0.2 for i in x], m_map, width=0.2, label='map')

    ax2.set_xticks(list(x))
    ax2.set_xticklabels([f"N={n}" for n in N_values])
    ax2.set_title("Память (МБ)")
    ax2.legend()

    plt.savefig("hw2_squares.png", dpi=150, bbox_inches="tight")
    plt.show()