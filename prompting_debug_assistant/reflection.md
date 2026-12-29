Reflection on AI-Assisted Debugging

Introduction

In this project, I used an AI assistant to analyze, explain, and fix five buggy code snippets across Python (bug1.py, bug2.py, bug3.py), JavaScript (bug4.js), and Bash (bug5.sh). To be completely honest, I did not just use AI as a small helper—I relied on it for almost the entire project. It identified every bug, wrote every fix, and helped me build all of my documentation files. My real goal was to finish the assignment while honestly seeing how much AI can do and where a human still has to step in.

AI Strengths

The AI was very strong at finding and fixing the actual code bugs. The easiest bugs for it to solve were the missing fi syntax error in bug5.sh and the off-by-one loop error in bug1.py. For bug1.py, the AI immediately explained the exact issue:

"The loop uses range(len(scores) - 1), which stops one element early and skips the last score (91)."

It also quickly fixed the backwards if/elif order in bug2.py, the ZeroDivisionError on an empty list in bug3.py, and the string-addition bug in bug4.js by changing total = total + item.price; to total = total + Number(item.price);. Overall, AI made the entire process much faster than debugging alone.

AI Weaknesses

While the AI handled the code easily, it had limits outside of the code itself. It could not open my GitHub repository link directly, so I had to send screenshots and error logs to get help. We also ran into confusing issues with folder paths and how the school's automated checker read files like bug_descriptions.md and bug5.sh (which was supposed to stay broken in bug_snippets/). Another weakness is that AI makes it very easy to stop thinking for yourself—since its answers sound confident, I did not make any manual edits to its code fixes.

Human Role

Even though I relied heavily on AI, my role as a human was still required to finish the project. I had to move files into the right GitHub folders, rename files, commit changes, run the automated checker, and paste errors back into the chat when something failed. I also had to make sure the final reports were honest about how I worked and did not claim manual edits I never made.

Conclusion

My trust level in AI is high for common bugs like syntax errors, loops, empty lists, and data types, because every fix worked as expected. It clearly speeds up debugging and explains problems in simple English. At the same time, this project showed me that in real-world debugging, AI cannot replace human responsibility—you still have to manage your files, run the actual checks, and stay honest about what you understand and verify.
