
# Generate and append the next 4 even numbers
def append_evens(my_list):
    start_num = my_list[-1]
    for i in range(1, 5):
        next_even = start_num + (i * 2)
        my_list.append(next_even)
    return my_list

# Adjust for the number of primes used (the number of primes used can rawly expand the mirror)
# primes_list is all current primes, and spin_flip is the current spin_flip configurations
def adjust_mirror(primes_list, spin_flip):
    prime_count = len(primes_list)
    mirrorSize = prime_count // 11
    adjusted_spin_flip_options = [n * 2 for n in range(1, mirrorSize + 1)]

    if len(adjusted_spin_flip_options) > len(spin_flip):
        print("adjusting mirror; the number of primes is: " + str(prime_count))
        return adjusted_spin_flip_options
    else:
        return spin_flip

if __name__ == '__main__':
    # foundation of 9 digits
    numberSet = [2, 3, 5, 7]
    primes = [2, 3, 5, 7]
    primes_to_generate = 1000

    # how much of 3.1415 mirror is used (2 is none, 4 is 15, 6 is 14, 8 is 3)
    spin_flip = [2, 4, 6, 8]

    # generate 1000 primes to test
    while len(primes) <= primes_to_generate:
        option = current_number + spin
        if option not in numberSet:
            numberSet.append(option)
        spin_options = [None] * len(spin_flip)
        current_number = numberSet[-1]
        current_prime = primes[-1]
        next_prime = 0

        spin_flip = adjust_mirror(primes, spin_flip)

        for spin in spin_flip:
            numberSet.append(current_number + spin)
            spin_options = [current_prime + spin for spin in spin_flip]

        for index, option in enumerate(spin_options):
            # print(f"{index}: {option}")
            has_prime_factor = any(option % n == 0 for n in primes)

            if not has_prime_factor:
                next_prime = option

                last_index = len(spin_options) - 1
                if index == last_index:
                    print("full mirror used: ")
                    print(spin_flip)
                    spin_flip = append_evens(spin_flip)
                break

        primes.append(next_prime)

    print("\n" + str(primes_to_generate) + " primes generated: ")
    print(primes)
