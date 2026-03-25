import os
# Custom pseudorandom number generator with a random initial seed
class PRNG:
    def __init__(self, seed=None):
        # Use a truly random seed if no seed is provided
        if seed is None:
            seed = int.from_bytes(os.urandom(4), 'big')  # Generate a random 32-bit integer
        self.state = seed

    def randint(self, low, high):
        # Simple linear congruential generator (LCG)
        self.state = (1103515245 * self.state + 12345) % (2**31)
        return low + (self.state % (high - low + 1))

# Generate logistics dataset
def generate_logistics_dataset(num_warehouses=100, max_packages=1000, seed=None):
    """Generates a logistics dataset with a random or specified seed."""
    prng = PRNG(seed)  # Initialize PRNG with the seed or a random one
    data = []
    for i in range(1, num_warehouses + 1):
        warehouse_id = f"WH-{str(i).zfill(3)}"
        priority_level = prng.randint(1, 5)
        package_count = prng.randint(0, max_packages)
        data.append([warehouse_id, priority_level, package_count])
    return data

# Save dataset to a CSV file
def save_to_csv(data, file_name):
    """Saves the dataset to a CSV file."""
    with open(file_name, "w") as file:
        # Write the header
        file.write("Warehouse_ID,Priority_Level,Package_Count\n")
        # Write each row
        for row in data:
            file.write(",".join(map(str, row)) + "\n")


######### YOUR CODE GOES HERE ---  You shoud define here two_level_sorting and the 3 sorting functions

counter = 0


def bubble_sort(dataset, key_index):

    global counter  # Global counter to track the number of comparisons
    n = len(dataset)  # Total number of items in the dataset

    if key_index == 2:  # If sorting by the secondary key
        # Grouping data by unique priority levels
        for priority_level in set(item[1] for item in dataset):
            grouped_data = [item for item in dataset if item[1] == priority_level]
            group_size = len(grouped_data)

            # Perform bubble sort on the grouped data
            for i in range(group_size):

                for j in range(0, group_size - i - 1):

                    if grouped_data[j][key_index] > grouped_data[j + 1][key_index]:
                        # Swap if the current item is greater than the next
                        grouped_data[j], grouped_data[j + 1] = grouped_data[j + 1], grouped_data[j]
                    counter += 1  # Increment counter for each comparison

            # Update the original data with the sorted group
            group_indices = [index for index in range(n) if dataset[index][1] == priority_level]

            for sorted_index in range(group_size):
                dataset[group_indices[sorted_index]] = grouped_data[sorted_index]

    else:  # If sorting by the primary key

        for i in range(n):  # Outer loop for each pass

            for j in range(0, n - i - 1):  # Inner loop for comparisons

                if dataset[j][key_index] > dataset[j + 1][key_index]:
                    # Swap if the current item is greater than the next
                    dataset[j], dataset[j + 1] = dataset[j + 1], dataset[j]
                counter += 1  # Increment counter for each comparison

    return dataset


def merge_sort(dataset, key_index):

    global merge_sort_counter_pr, merge_sort_counter_pc  # Global counters for primary and secondary sort comparisons

    def merge(left_half, right_half, key_index):
        global counter
        merged_result = []  # Resultant merged list
        left_index = 0  # Pointer for the left half
        right_index = 0  # Pointer for the right half

        # Merge the two halves while maintaining sorted order
        while left_index < len(left_half) and right_index < len(right_half):

            if left_half[left_index][key_index] <= right_half[right_index][key_index]:
                merged_result.append(left_half[left_index])  # Add from left half
                left_index += 1

            else:
                merged_result.append(right_half[right_index])  # Add from right half
                right_index += 1
                # Increment comparison counter based on the key index
                counter += 1

        # Append any remaining elements from the left and right halves
        merged_result.extend(left_half[left_index:])
        merged_result.extend(right_half[right_index:])
        return merged_result

    # Base case: a single element or empty list is already sorted
    if len(dataset) <= 1:
        return dataset

    # Recursive case: split data into two halves
    mid_point = len(dataset) // 2
    left_half = merge_sort(dataset[:mid_point], key_index)  # Sort left half
    right_half = merge_sort(dataset[mid_point:], key_index)  # Sort right half

    # Merge the sorted halves
    return merge(left_half, right_half, key_index)


def quick_sort(dataset, key_index):

    global counter  # Global counter to track the number of comparisons

    # Base case: If the dataset has 1 or no elements, it is already sorted
    if len(dataset) <= 1:
        return dataset

    # Choose the pivot element (middle element of the dataset)
    pivot_element = dataset[len(dataset) // 2]

    # Partition the dataset into three groups:
    # - smaller: Elements less than the pivot based on the key index
    # - equal: Elements equal to the pivot based on the key index
    # - larger: Elements greater than the pivot based on the key index
    smaller_partition = [item for item in dataset if item[key_index] < pivot_element[key_index]]
    equal_partition = [item for item in dataset if item[key_index] == pivot_element[key_index]]
    larger_partition = [item for item in dataset if item[key_index] > pivot_element[key_index]]

    # Increment the comparison counter based on the key index
    if key_index == 1:  # Primary key
        counter += 1

    elif key_index == 2:  # Secondary key
        counter += 1

    # Recursively sort the smaller and larger partitions, then combine the results
    return quick_sort(smaller_partition, key_index) + equal_partition + quick_sort(larger_partition, key_index)


def two_level_sorting(sort_function, dataset):

    global counter  # Global counter to track comparisons

    # Create separate copies of the dataset for independent sorting
    dataset_copy1 = dataset.copy()
    dataset_copy2 = dataset.copy()
    dataset_copy3 = dataset.copy()

    if sort_function == bubble_sort:
        # First level sorting by primary key (key_index = 1)
        sorted_by_priority = sort_function(dataset_copy1, 1)
        bubble_sort_counter_priority = counter  # Track comparisons for the first level
        counter = 0  # Reset counter for the second level

        # Second level sorting by secondary key (key_index = 2)
        sorted_by_cost = sort_function(sorted_by_priority, 2)
        bubble_sort_counter_cost = counter  # Track comparisons for the second level
        counter = 0  # Reset counter for subsequent use

        return sorted_by_cost, bubble_sort_counter_priority, bubble_sort_counter_cost

    if sort_function == merge_sort:
        # First level sorting by primary key (key_index = 1)
        sorted_by_priority = merge_sort(dataset_copy2, 1)
        merge_sort_counter_priority = counter  # Track comparisons for the first level
        counter = 0  # Reset counter for the second level

        # Second level sorting: Group data by priority and sort each group by secondary key (key_index = 2)
        sorted_result = []

        for priority_level in set(item[1] for item in sorted_by_priority):
            group = [item for item in sorted_by_priority if item[1] == priority_level]
            sorted_group = merge_sort(group, 2)  # Sort group by secondary key
            sorted_result.extend(sorted_group)  # Combine sorted groups

        merge_sort_counter_cost = counter  # Track comparisons for the second level
        counter = 0  # Reset counter for subsequent use

        return sorted_result, merge_sort_counter_priority, merge_sort_counter_cost

    if sort_function == quick_sort:
        # First level sorting by primary key (key_index = 1)
        sorted_by_priority = quick_sort(dataset_copy3, 1)
        quick_sort_counter_priority = counter  # Track comparisons for the first level
        counter = 0  # Reset counter for the second level

        # Second level sorting: Group data by priority and sort each group by secondary key (key_index = 2)
        sorted_result = []

        for priority_level in set(item[1] for item in sorted_by_priority):
            group = [item for item in sorted_by_priority if item[1] == priority_level]
            sorted_group = quick_sort(group, 2)  # Sort group by secondary key
            sorted_result.extend(sorted_group)  # Combine sorted groups

        quick_sort_counter_cost = counter  # Track comparisons for the second level
        counter = 0  # Reset counter for subsequent use

        return sorted_result, quick_sort_counter_priority, quick_sort_counter_cost


#########

def write_output_file(
        bubble_sorted, merge_sorted, quick_sorted,
        bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
        bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
        merge_check, quick_check
):
    """Write sorted results and comparisons to the output file."""
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as file:
        file.write("=== Bubble Sorted Results ===\n")
        # file.write(bubble_sorted.to_string() + "\n\n")
        file.write("Warehouse_ID  Priority_Level  Package_Count\n")
        file.write("-" * 40 + "\n")
        for row in bubble_sorted:
            file.write(f"{row[0]:<12}  {row[1]:<14}  {row[2]:<13}\n")
        file.write("\n")
        file.write("=== Comparison Results ===\n")
        if merge_check:
            file.write("Merge and Bubble sorts are identical.\n")
        else:
            file.write("Merge and Bubble sorts differ.\n")

        if quick_check:
            file.write("Quick and Bubble sorts are identical.\n")
        else:
            file.write("Quick and Bubble sorts differ.\n")

        file.write("\n=== Sort Performance Metrics ===\n")
        file.write(f"Bubble priority sort iteration count: {bubble_sort_pl_iterations}\n")
        file.write(f"Merge priority sort n_of right array is smaller than left: {merge_sort_pl_counter}\n")
        file.write(f"Quick priority sort recursive step count: {quick_sort_pl_counter}\n\n")

        file.write(f"Bubble package count sort iteration count: {bubble_sort_pc_iterations}\n")
        file.write(f"Merge package count n_of right array is smaller than left: {merge_sort_pc_counter}\n")
        file.write(f"Quick package count sort recursive step count: {quick_sort_pc_counter}\n")

    print(f"Results written to {OUTPUT_FILE}")


if __name__ == "__main__":
    # File paths and dataset size
    # Specify paths for input and output files
    INPUT_FILE = "hw05_input"  # Path where the generated dataset will be saved
    OUTPUT_FILE = "hw05_output"  # Path where the sorted results and metrics will be saved
    SIZE = 100  # Number of warehouses in the dataset

    # Generate the dataset
    dataset = generate_logistics_dataset(SIZE,
                                         max_packages=100)  # Generate a dataset with SIZE warehouses and max_packages packages

    # Save the generated dataset to the input file
    save_to_csv(dataset, INPUT_FILE)

    ###############################################################################################################
    # Perform sorting and counting operations
    # Sort using Bubble Sort and count iterations for Priority Level (_pl_) and Package Count (_pc_)
    bubble_sorted, bubble_sort_pl_iterations, bubble_sort_pc_iterations = two_level_sorting(bubble_sort, dataset)

    # Sort using Merge Sort and count recursive steps for Priority Level and Package Count
    merge_sorted, merge_sort_pl_counter, merge_sort_pc_counter = two_level_sorting(merge_sort, dataset)

    # Sort using Quick Sort and count recursive steps for Priority Level and Package Count
    quick_sorted, quick_sort_pl_counter, quick_sort_pc_counter = two_level_sorting(quick_sort, dataset)
    ###############################################################################################################

    # Comparisons
    # Check if Merge Sort results match Bubble Sort results
    merge_check = merge_sorted == bubble_sorted

    # Check if Quick Sort results match Bubble Sort results
    quick_check = quick_sorted == bubble_sorted

    # Write results and metrics to the output file
    write_output_file(
        bubble_sorted, merge_sorted, quick_sorted,
        bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
        bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
        merge_check, quick_check
    )

