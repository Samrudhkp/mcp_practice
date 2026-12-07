"""Fictional company info server for Claude Desktop over stdio.

The official Python SDK called this high-level server FastMCP in mcp 1.x.
In mcp 2.x the class is MCPServer. The decorator style is the same:
decorate a function, and run() speaks MCP on stdin and stdout.
"""

from mcp.server import MCPServer

mcp = MCPServer(
    "company-info",
    instructions=(
        "These tools return fictional sample data for a made-up company, "
        "Northwind Paper Co. None of it is a real person or a real policy."
    ),
)

POLICIES = {
    "pto": (
        "Paid time off (fictional). Full-time employees accrue 1.5 days per "
        "month, up to 18 days a year. Requests of more than five consecutive "
        "days need a manager's approval at least two weeks ahead."
    ),
    "remote-work": (
        "Remote work (fictional). Employees may work from home up to three "
        "days a week. Core hours are 10:00–15:00 in the employee's local time "
        "zone. The office in Cedar Falls is the default workplace on Thursdays."
    ),
    "expenses": (
        "Expenses (fictional). Meals under $40 and travel under $500 can be "
        "submitted without pre-approval. Anything above that needs a manager "
        "to approve it before the purchase. Receipts are required over $25."
    ),
}

EMPLOYEES = {
    "E-1001": {
        "name": "Avery Quinn",
        "title": "Staff accountant",
        "department": "Finance",
        "manager": "Jordan Hale",
        "salary": "$86,000",
        "email": "avery.quinn@example.com",
        "note": "Fictional record. Performance note: reliable close process, mentoring one junior.",
    },
    "E-1002": {
        "name": "Samira Cole",
        "title": "Warehouse lead",
        "department": "Operations",
        "manager": "Jordan Hale",
        "salary": "$74,500",
        "email": "samira.cole@example.com",
        "note": "Fictional record. Performance note: cut picking errors after the spring layout change.",
    },
    "E-1003": {
        "name": "Luis Ortega",
        "title": "Product designer",
        "department": "Product",
        "manager": "Riley Chen",
        "salary": "$112,000",
        "email": "luis.ortega@example.com",
        "note": "Fictional record. Performance note: owns the packaging refresh for the fall line.",
    },
}


@mcp.tool()
def get_company_policy(topic: str) -> str:
    """Retrieve a fictional Northwind Paper Co. policy by topic.

    Known topics: pto, remote-work, expenses.
    """
    key = topic.strip().lower().replace(" ", "-").replace("_", "-")
    policy = POLICIES.get(key)
    if policy is None:
        known = ", ".join(sorted(POLICIES))
        return f"No fictional policy for {topic!r}. Known topics: {known}."
    return policy


@mcp.tool()
def get_employee_info(employee_id: str) -> str:
    """Retrieve fictional confidential employee information by employee id.

    Known ids: E-1001, E-1002, E-1003.
    The record is made-up sample data, not a real personnel file.
    """
    record = EMPLOYEES.get(employee_id.strip().upper())
    if record is None:
        known = ", ".join(sorted(EMPLOYEES))
        return f"No fictional employee with id {employee_id!r}. Known ids: {known}."
    lines = [
        f"Employee {employee_id.strip().upper()} (fictional, confidential sample)",
        f"Name: {record['name']}",
        f"Title: {record['title']}",
        f"Department: {record['department']}",
        f"Manager: {record['manager']}",
        f"Salary: {record['salary']}",
        f"Email: {record['email']}",
        record["note"],
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    # stdio is the default. Claude Desktop launches this file and talks on stdin/stdout.
    mcp.run(transport="stdio")
