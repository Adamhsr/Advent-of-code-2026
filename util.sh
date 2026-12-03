#!/bin/bash

program_name=$(basename $0)

function usage_text {
    echo "Usage:"
    echo "  $program_name run <day> [part]: Run the specified day and part."
    echo "  $program_name time <day> <part> [iterations]: Time the specified day and part."
    echo "  $program_name create <day>: Create a new day directory with template files."
}

function format_day {
    if [ $1 -lt 10 ]; then
        echo "0$1"
        return 0
    fi;
    echo "$1"
}

function day_folder {
    echo "./Day_$(format_day $1)"
}

function day_exists {
    if ls $(day_folder $1) &>/dev/null; then
        return 0
    fi
    return 1
}

function is_number {
    if [ -n "$1" ] && [ "$1" -eq "$1" ] 2>/dev/null; then
        return 0;
    else
        return 1;
    fi
}

function python_template {
    input_file="$(day_folder $1)/input.txt"
    echo "with open('$input_file', 'r') as file:" > $2
    echo "    inp = [x for x in file.read().split(\"\n\")]" >> $2
}

function run_solution {
    day=$1
    part=$2
    python3 $(day_folder $day)/pt$part.py
}

function time_solution {
    day=$1
    part=$2
    iterations=$3

    totalTime=$(TIMEFORMAT=%R bash -c "time for i in {1..$iterations}; do python3 $(day_folder $day)/pt$part.py &>/dev/null; done" 2>&1)
    echo "$totalTime $iterations" | awk '{printf "%.3f", ($1 / $2)}'
}

if [ $# -lt 2 ]; then
    usage_text
    exit 1
fi

# run <day> [part]
if [ "$1" == "run" ]; then
    if [ $# -gt 3 ]; then
        usage_text
        exit 1
    fi


    day=$2
    if !(is_number $day); then
        echo "run: Day must be a number"
        exit 1
    fi
    
    part=-1

    if [ $# -eq 3 ]; then
        part=$3

        # bounds checking for part
        if !(is_number $part); then
            echo "run: Part must be a number"
            exit 1
        fi
        if [ $part -lt 1 ] || [ $part -gt 2 ]; then
            echo "run: Part must be one of [1, 2]"
            exit 1
        fi
    fi


    if day_exists $day; then
        if [ $part -eq -1 ] || [ $part -eq 1 ]; then
            echo "Running solution for day $day, part 1"
            run $day 1
        fi

        if [ $part -eq -1 ] || [ $part -eq 2 ]; then
            echo "Running solution for day $day, part 2"
            run $day 2
        fi

        exit 0
    fi

    echo "run: Day $day does not exist"
    exit 1

fi

# time <day> <part>
if [ "$1" == "time" ]; then
    if [ $# -gt 4 ] || [ $# -lt 3 ]; then
        usage_text
        exit 1
    fi

    day=$2

    if !(is_number $day); then
        echo "time: Day must be a number"
        exit 1
    fi

    part=$3

    # bounds checking for part
    if !(is_number $part); then
        echo "time: Part must be a number"
        exit 1
    fi
    if [ $part -lt 1 ] || [ $part -gt 2 ]; then
        echo "time: Part must be one of [1, 2]"
        exit 1
    fi

    if ! day_exists $day; then
        echo "time: Day $day does not exist"
        exit 1
    fi

    iterations=10

    if [ $# -eq 4 ]; then
        iterations=$4

        # bounds checking for part
        if !(is_number $iterations); then
            echo "time: Iterations must be a number"
            exit 1
        fi
        if [ $part -lt 1 ]; then
            echo "time: Iterations must be a positive number"
            exit 1
        fi
    fi

    echo "Running Day $day part $part for $iterations iterations..."
    echo "Took $(time_solution $day $part $iterations) seconds on average"

fi

# create <day>
if [ "$1" == "create" ]; then
    if [ $# -gt 2 ]; then
        usage_text
        exit 1
    fi
    
    day=$2
    
    if !(is_number $day); then
        echo "create: Day must be a number"
        exit 1
    fi

    if day_exists $day; then
        echo "create: Day $day already exists: $(day_folder $day)"
        exit 0
    fi

    echo "Creating directory and template files for day $day"

    mkdir $(day_folder $day)
    python_template $day $(day_folder $day)/pt1.py
    python_template $day $(day_folder $day)/pt2.py
    touch $(day_folder $day)/input.txt
fi

        