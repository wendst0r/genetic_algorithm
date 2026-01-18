import random
a = 4
b = -5
c = -26
d = 2

X_MIN = -10
X_MAX = 53

GENE_LENGTH = 16 
POP_SIZE = 4 
NUM_CROSSOVERS = 2 
NUM_MUTATIONS = 1 
MAX_GENERATIONS = 100

def f(x):
    return a + b * x + c * x * x + d * x * x * x

# Преобразование битов в число x
def bits_to_x(bits):
    binary_str = ""
    for bit in bits:
        binary_str = binary_str + str(bit)
    integer_value = int(binary_str, 2)
    x = X_MIN + (X_MAX - X_MIN) * integer_value / (2**GENE_LENGTH - 1)
    return x

# Создание случайной особи (битовой строки)
def create_individual():
    individual = []
    for i in range(GENE_LENGTH):
        bit = random.randint(0, 1)
        individual.append(bit)
    return individual

# Скрещивание двух родителей (одноточечный кроссовер)
def crossover(parent1, parent2):
    point = random.randint(1, GENE_LENGTH - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

# Мутация: инвертировать один случайный бит
def mutate(individual):
    index = random.randint(0, GENE_LENGTH - 1)
    if individual[index] == 0:
        individual[index] = 1
    else:
        individual[index] = 0

# Турнирный отбор
def tournament_selection(population, goal):
    # Выбираем 2 случайных особи
    i1 = random.randint(0, len(population) - 1)
    i2 = random.randint(0, len(population) - 1)
    ind1 = population[i1]
    ind2 = population[i2]

    x1 = bits_to_x(ind1)
    x2 = bits_to_x(ind2)
    f1 = f(x1)
    f2 = f(x2)

    if goal == "max":
        if f1 > f2:
            return ind1
        else:
            return ind2
    else:  # goal == "min"
        if f1 < f2:
            return ind1
        else:
            return ind2

def find_maximum():
    print("\n=== Поиск максимума ===")
    population = []
    for i in range(POP_SIZE):
        population.append(create_individual())

    best_x = 0.0
    best_f = -1000000.0

    for gen in range(1, MAX_GENERATIONS + 1):
        # Находим текущую лучшую особь
        current_best = population[0]
        for ind in population:
            x = bits_to_x(ind)
            val = f(x)
            x_best = bits_to_x(current_best)
            val_best = f(x_best)
            if val > val_best:
                current_best = ind

        x = bits_to_x(current_best)
        f_val = f(x)
        if f_val > best_f:
            best_f = f_val
            best_x = x

        print("Поколение {:3d}: best_x ={:8.4f}, best_f(x) ={:10.4f}".format(gen, x, f_val))

        # Создаём новую популяцию
        new_population = []
        for i in range(NUM_CROSSOVERS):
            parent1 = tournament_selection(population, "max")
            parent2 = tournament_selection(population, "max")
            child1, child2 = crossover(parent1, parent2)
            new_population.append(child1)
            new_population.append(child2)

        # Мутация одного случайного потомка
        if NUM_MUTATIONS > 0:
            mutant_index = random.randint(0, len(new_population) - 1)
            mutate(new_population[mutant_index])

        population = new_population

    return best_x, best_f

def find_minimum():
    print("\n=== Поиск минимума ===")
    population = []
    for i in range(POP_SIZE):
        population.append(create_individual())

    best_x = 0.0
    best_f = 1000000.0 

    for gen in range(1, MAX_GENERATIONS + 1):
        current_best = population[0]
        for ind in population:
            x = bits_to_x(ind)
            val = f(x)
            x_best = bits_to_x(current_best)
            val_best = f(x_best)
            if val < val_best:
                current_best = ind

        x = bits_to_x(current_best)
        f_val = f(x)
        if f_val < best_f:
            best_f = f_val
            best_x = x

        print("Поколение {:3d}: best_x ={:8.4f}, best_f(x) ={:10.4f}".format(gen, x, f_val))

        new_population = []
        for i in range(NUM_CROSSOVERS):
            parent1 = tournament_selection(population, "min")
            parent2 = tournament_selection(population, "min")
            child1, child2 = crossover(parent1, parent2)
            new_population.append(child1)
            new_population.append(child2)

        if NUM_MUTATIONS > 0:
            mutant_index = random.randint(0, len(new_population) - 1)
            mutate(new_population[mutant_index])

        population = new_population

    return best_x, best_f

while True:
    x_max, f_max = find_maximum()
    x_min, f_min = find_minimum()

    print("\nИТОГОВЫЙ РЕЗУЛЬТАТ:")
    print("Максимум: x = {:.4f}, f(x) = {:10.4f}".format(x_max, f_max))
    print("Минимум:  x = {:.4f}, f(x) = {:10.4f}".format(x_min, f_min))

    print("\nEnter для повторного запуска или q для выхода.")
    user_input = input()
    if user_input.lower() == 'q':
        break
