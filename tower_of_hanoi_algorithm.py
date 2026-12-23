def hanoi_solver(number_of_discs):
    tower1 = [(number_of_discs - i) for i in range(number_of_discs)]
    tower2 = list()
    tower3 = list()
    towers = [tower1, tower2, tower3]
    just_moved = 0
    output = [f"{tower1} {tower2} {tower3}"]
    
    for i in range(2**number_of_discs - 1):
        smallest_disc = number_of_discs + 1
        smallest_tower = -1
        for i in range(3):
            if towers[i] and towers[i][-1] != just_moved and towers[i][-1] < smallest_disc:
                smallest_disc = towers[i][-1]
                smallest_tower = i

        available_top_discs = list()
        available_towers = list()
        for i in range(len(towers)):
            if not towers[i]:
                available_top_discs.append(0)
                available_towers.append(i)
            elif towers[i][-1] > smallest_disc and (towers[i][-1] - smallest_disc) % 2 != 0:
                available_top_discs.append(towers[i][-1])
                available_towers.append(i)

        towers[smallest_tower].pop()
        if sum(available_top_discs) == 0:
            if number_of_discs % 2 == 0:
                towers[available_towers[0]].append(smallest_disc)
            else:
                towers[available_towers[-1]].append(smallest_disc)
        else:
            for i in range(len(available_top_discs)):
                if available_top_discs[i] != 0:
                    non_zero = available_towers[i]
            towers[non_zero].append(smallest_disc)
        output.append(f"{tower1} {tower2} {tower3}")
        just_moved = smallest_disc
    return('\n'.join(output))
    
print(hanoi_solver(6))