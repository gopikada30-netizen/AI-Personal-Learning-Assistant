def generate_dynamic_quiz(text):

    text = text.lower()

    # DBMS Quiz
    if "dbms" in text or "database" in text:

        return [

            {
                "question": "What does DBMS stand for?",
                "options": [
                    "Database Management System",
                    "Data Backup Management System",
                    "Digital Business Management System",
                    "Database Monitoring Service"
                ],
                "answer": 0
            },

            {
                "question": "Which model stores data in tables?",
                "options": [
                    "Hierarchical Model",
                    "Network Model",
                    "Relational Model",
                    "Tree Model"
                ],
                "answer": 2
            },

            {
                "question": "Which key uniquely identifies a record?",
                "options": [
                    "Foreign Key",
                    "Primary Key",
                    "Candidate Key",
                    "Composite Key"
                ],
                "answer": 1
            }

        ]

    # Python Quiz
    elif "python" in text:

        return [

            {
                "question": "Python is a _____ language.",
                "options": [
                    "Programming",
                    "Database",
                    "Network",
                    "Markup"
                ],
                "answer": 0
            },

            {
                "question": "Which symbol is used for comments?",
                "options": [
                    "//",
                    "#",
                    "*",
                    "%"
                ],
                "answer": 1
            },

            {
                "question": "Which keyword is used to define a function?",
                "options": [
                    "function",
                    "define",
                    "def",
                    "func"
                ],
                "answer": 2
            }

        ]

    # Machine Learning Quiz
    elif "machine learning" in text or "artificial intelligence" in text:

        return [

            {
                "question": "Machine Learning is a subset of?",
                "options": [
                    "AI",
                    "DBMS",
                    "Networking",
                    "Cloud"
                ],
                "answer": 0
            },

            {
                "question": "Which algorithm is commonly used for classification?",
                "options": [
                    "Decision Tree",
                    "Bubble Sort",
                    "DFS",
                    "BFS"
                ],
                "answer": 0
            },

            {
                "question": "What does AI stand for?",
                "options": [
                    "Artificial Intelligence",
                    "Automatic Information",
                    "Advanced Internet",
                    "Artificial Integration"
                ],
                "answer": 0
            }

        ]

    # Default Quiz
    else:

        return [

            {
                "question": "What is the main purpose of studying notes before a test?",
                "options": [
                    "To improve understanding",
                    "To waste time",
                    "To avoid learning",
                    "None of the above"
                ],
                "answer": 0
            },

            {
                "question": "Which activity helps improve learning?",
                "options": [
                    "Revision",
                    "Ignoring notes",
                    "Skipping classes",
                    "Avoiding practice"
                ],
                "answer": 0
            }

        ]