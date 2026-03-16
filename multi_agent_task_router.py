"""
Multi-Agent Task Router

Use Case:
This project simulates a simple Agentic AI routing system.
It processes multiple incoming tasks and decides which AI agent
should handle each task based on task type, urgency, complexity
and tool requirements.

Concepts used:
- variables
- input
- if / elif / else
- nested conditions
- logical operators
- for loop
- counters
- summary reporting
"""

print("=== Multi-Agent Task Router ===")

total_tasks = int(input("Enter total number of tasks: "))

if total_tasks <= 0:
    print("Invalid input: Total tasks must be greater than 0.")
else:
    research_agent_count = 0
    coding_agent_count = 0
    writing_agent_count = 0
    data_agent_count = 0
    fallback_agent_count = 0
    high_priority_count = 0
    processed_tasks = 0

    for task_number in range(1, total_tasks + 1):
        print("\n-----------------------------------")
        print("Task", task_number)
        print("-----------------------------------")

        task_name = input("Enter task name: ")
        task_type = input("Enter task type (research/coding/writing/data): ").lower()
        urgency = input("Enter urgency (low/medium/high): ").lower()
        complexity = input("Enter complexity (low/medium/high): ").lower()
        tools_required = input("Are external tools required? (yes/no): ").lower()

        # Task type validation with second chance
        if task_type != "research" and task_type != "coding" and task_type != "writing" and task_type != "data":
            print("Rule: Task type must be research, coding, writing or data.")
            task_type = input("Enter task type again: ").lower()

            if task_type != "research" and task_type != "coding" and task_type != "writing" and task_type != "data":
                print("Invalid again. Task routed to Fallback Agent.")
                assigned_agent = "Fallback Agent"
                fallback_agent_count += 1
                processed_tasks += 1
                print("Task Name:", task_name)
                print("Assigned Agent:", assigned_agent)
                continue

        # Urgency validation with second chance
        if urgency != "low" and urgency != "medium" and urgency != "high":
            print("Rule: Urgency must be low, medium or high.")
            urgency = input("Enter urgency again: ").lower()

            if urgency != "low" and urgency != "medium" and urgency != "high":
                print("Invalid again. Task routed to Fallback Agent.")
                assigned_agent = "Fallback Agent"
                fallback_agent_count += 1
                processed_tasks += 1
                print("Task Name:", task_name)
                print("Assigned Agent:", assigned_agent)
                continue

        # Complexity validation with second chance
        if complexity != "low" and complexity != "medium" and complexity != "high":
            print("Rule: Complexity must be low, medium or high.")
            complexity = input("Enter complexity again: ").lower()

            if complexity != "low" and complexity != "medium" and complexity != "high":
                print("Invalid again. Task routed to Fallback Agent.")
                assigned_agent = "Fallback Agent"
                fallback_agent_count += 1
                processed_tasks += 1
                print("Task Name:", task_name)
                print("Assigned Agent:", assigned_agent)
                continue

        # Tools required validation with second chance
        if tools_required != "yes" and tools_required != "no":
            print("Rule: Please answer yes or no.")
            tools_required = input("Are external tools required? (yes/no): ").lower()

            if tools_required != "yes" and tools_required != "no":
                print("Invalid again. Task routed to Fallback Agent.")
                assigned_agent = "Fallback Agent"
                fallback_agent_count += 1
                processed_tasks += 1
                print("Task Name:", task_name)
                print("Assigned Agent:", assigned_agent)
                continue

        # Count high priority tasks
        if urgency == "high":
            high_priority_count += 1

        # Routing logic
        if task_type == "coding":
            if complexity == "high" and tools_required == "yes":
                assigned_agent = "Coding Agent"
            elif complexity == "medium" or complexity == "low":
                assigned_agent = "Coding Agent"
            else:
                assigned_agent = "Fallback Agent"

        elif task_type == "research":
            if urgency == "high" and tools_required == "yes":
                assigned_agent = "Research Agent"
            else:
                assigned_agent = "Research Agent"

        elif task_type == "writing":
            if complexity == "high" and urgency == "high":
                assigned_agent = "Writing Agent"
            else:
                assigned_agent = "Writing Agent"

        elif task_type == "data":
            if tools_required == "yes":
                assigned_agent = "Data Agent"
            else:
                assigned_agent = "Data Agent"

        else:
            assigned_agent = "Fallback Agent"

        # Update counters
        if assigned_agent == "Research Agent":
            research_agent_count += 1
        elif assigned_agent == "Coding Agent":
            coding_agent_count += 1
        elif assigned_agent == "Writing Agent":
            writing_agent_count += 1
        elif assigned_agent == "Data Agent":
            data_agent_count += 1
        else:
            fallback_agent_count += 1

        processed_tasks += 1

        print("\nTask Routing Result")
        print("Task Name:", task_name)
        print("Assigned Agent:", assigned_agent)

    print("\n=== Final Routing Summary ===")
    print("Total Tasks Entered:", total_tasks)
    print("Total Tasks Processed:", processed_tasks)
    print("Research Agent Tasks:", research_agent_count)
    print("Coding Agent Tasks:", coding_agent_count)
    print("Writing Agent Tasks:", writing_agent_count)
    print("Data Agent Tasks:", data_agent_count)
    print("Fallback Agent Tasks:", fallback_agent_count)
    print("High Priority Tasks:", high_priority_count)