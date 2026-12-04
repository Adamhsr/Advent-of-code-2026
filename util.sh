#!/bin/bash

# usage_text =>
function usage_text {
    echo "Usage:"
    echo "  $program_name run <day> [part]: Run the specified day and part."
    echo "  $program_name time <day> <part> [iterations]: Time the specified day and part."
    echo "  $program_name create <day>: Create a new day directory with template files."
}

# format_day <day> => bool
function format_day {
    if [ $1 -lt 10 ]; then
        echo "0$1"
        return 0
    fi;
    echo "$1"
}

# day_folder <day> =>
function day_folder {
    echo "./Day_$(format_day $1)"
}

# day_exists <day> => bool
function day_exists {
    if ls $(day_folder $1) &>/dev/null; then
        return 0
    fi
    return 1
}

# is_number <input> => bool
function is_number {
    if [ -n "$1" ] && [ "$1" -eq "$1" ] 2>/dev/null; then
        return 0;
    else
        return 1;
    fi
}

# python_template <day> =>
function python_template {
    echo "with open('$(day_folder $1)/input.txt', 'r') as file:" > $2
    echo "    inp = [x for x in file.read().split(\"\n\")]" >> $2
}

# run_solution <day> <part> =>
function run_solution {
    python3 $(day_folder $1)/pt$2.py
}

# time_solution <day> <part> <iterations> =>
function time_solution {
    totalTime=$(TIMEFORMAT=%R bash -c "time for i in {1..$3}; do python3 $(day_folder $1)/pt$2.py &>/dev/null; done" 2>&1)
    echo "$totalTime $3" | awk '{printf "%.3f", ($1 / $2)}'
}

function command_run {
    if [ $# -gt 3 ] || [ $# -lt 2 ]; then
        usage_text
        return 1
    fi

    day=$2
    if !(is_number $day); then
        echo "run: Day must be a number"
        return 1
    fi
    
    part=-1

    if [ $# -eq 3 ]; then
        part=$3

        # bounds checking for part
        if !(is_number $part); then
            echo "run: Part must be a number"
            return 1
        fi
        if [ $part -lt 1 ] || [ $part -gt 2 ]; then
            echo "run: Part must be one of [1, 2]"
            return 1
        fi
    fi

    if day_exists $day; then
        if [ $part -eq -1 ] || [ $part -eq 1 ]; then
            echo "Running solution for day $day, part 1"
            run_solution $day 1
        fi

        if [ $part -eq -1 ] || [ $part -eq 2 ]; then
            echo "Running solution for day $day, part 2"
            run_solution $day 2
        fi

        return 0
    fi

    echo "run: Day $day does not exist"
    return 1
}

function command_time {
if [ $# -gt 4 ] || [ $# -lt 3 ]; then
        usage_text
        return 1
    fi

    day=$2

    if !(is_number $day); then
        echo "time: Day must be a number"
        return 1
    fi

    part=$3

    # bounds checking for part
    if !(is_number $part); then
        echo "time: Part must be a number"
        return 1
    fi
    if [ $part -lt 1 ] || [ $part -gt 2 ]; then
        echo "time: Part must be one of [1, 2]"
        return 1
    fi

    if ! day_exists $day; then
        echo "time: Day $day does not exist"
        return 1
    fi

    iterations=10

    if [ $# -eq 4 ]; then
        iterations=$4

        # bounds checking for part
        if !(is_number $iterations); then
            echo "time: Iterations must be a number"
            return 1
        fi
        if [ $part -lt 1 ]; then
            echo "time: Iterations must be a positive number"
            return 1
        fi
    fi

    echo "Running Day $day part $part for $iterations iterations..."
    echo "Took $(time_solution $day $part $iterations) seconds on average"
    return 0
}

function command_create {
    if [ $# -ne 2 ]; then
        usage_text
        return 1
    fi
    
    day=$2
    
    if !(is_number $day); then
        echo "create: Day must be a number"
        return 1
    fi

    if day_exists $day; then
        echo "create: Day $day already exists: $(day_folder $day)"
        return 0
    fi

    echo "Creating directory and template files for day $day"

    mkdir $(day_folder $day)
    python_template $day $(day_folder $day)/pt1.py
    python_template $day $(day_folder $day)/pt2.py
    touch $(day_folder $day)/input.txt
    return 0
}

function run_a_command {
    if [ $# -lt 1 ]; then
        usage_text
        exit 1
    fi

    case "$1" in
        "run")
        if command_run $@; then
                exit 0
            else
                exit 1
            fi 
            ;;
        "time")
        if command_time $@; then
                exit 0
            else
                exit 1
            fi 
            ;;
        "create")
        if command_create $@; then
                exit 0
            else
                exit 1
            fi 
            ;;
        *)
            usage_text
            exit 1
    esac
}

program_name=$(basename $0)

run_a_command "$@"

        