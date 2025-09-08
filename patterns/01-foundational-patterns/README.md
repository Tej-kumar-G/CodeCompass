# Foundational Patterns 🎯

> **Essential techniques that solve 60% of coding interview problems**

These patterns form the backbone of algorithmic problem-solving. Master these first - they're used in combination with more advanced techniques and appear in the majority of coding interviews.

## 📋 Pattern Overview

| Pattern | Difficulty | Success Rate | Common In |
|---------|------------|--------------|-----------|
| [Two Pointers](#two-pointers) | ⭐⭐ Easy | 85% | Arrays, Strings, Linked Lists |
| [Hashing](#hashing) | ⭐ Easy | 90% | Any data lookup problem |
| [Searching](#searching) | ⭐⭐ Easy-Medium | 80% | Sorted data, Decision problems |
| [Sliding Window](#sliding-window) | ⭐⭐⭐ Medium | 70% | Subarray/Substring optimization |

---

## 🎯 Two Pointers
**Core Concept**: Use two pointers moving through data structure to solve problems efficiently

### When to Use
- ✅ Pair/triplet finding in sorted arrays
- ✅ Palindrome checking
- ✅ Array/string processing with two references
- ✅ Cycle detection in linked lists

### Pattern Variations
- **Opposite Direction**: Start from ends, move toward center
- **Same Direction**: Both start from beginning (fast-slow technique)
- **Fixed Distance**: Maintain constant gap between pointers

### 🔗 **[Go to Two Pointers →](two-pointers/)**

---

## 🗂️ Hashing  
**Core Concept**: Use hash tables for O(1) average lookup, insertion, and deletion

### When to Use
- ✅ Need fast lookups (O(1) average)
- ✅ Frequency counting problems
- ✅ Finding duplicates or unique elements
- ✅ Anagram detection
- ✅ Caching/memoization

### Pattern Variations
- **Frequency Maps**: Count occurrences of elements
- **Lookup Tables**: Store precomputed values
- **Set Operations**: Track seen elements
- **Index Mapping**: Map values to positions

### 🔗 **[Go to Hashing →](hashing/)**

---

## 🔍 Searching
**Core Concept**: Efficiently locate elements or determine existence in data structures

### When to Use  
- ✅ Sorted array/list searching
- ✅ Search space reduction problems
- ✅ Peak finding
- ✅ First/last occurrence finding
- ✅ Decision problems (can we achieve X?)

### Pattern Variations
- **Binary Search**: Classic O(log n) search in sorted data
- **Search in Rotated Arrays**: Handle sorted arrays with rotation
- **Peak Finding**: Find local or global maxima
- **Template-Based**: Standardized binary search patterns

### 🔗 **[Go to Searching →](searching/)**

---

## 🪟 Sliding Window
**Core Concept**: Maintain a window of elements that slides through the array/string

### When to Use
- ✅ Subarray/substring optimization problems
- ✅ Finding max/min in subarrays of fixed size
- ✅ Problems involving contiguous elements
- ✅ String pattern matching

### Pattern Variations
- **Fixed Size Window**: Constant window size throughout
- **Variable Size Window**: Window expands/contracts based on conditions
- **String Windows**: Character-based windowing with frequency maps
- **Multiple Windows**: Tracking multiple windows simultaneously

### 🔗 **[Go to Sliding Window →](sliding-window/)**

---

## 🎓 Learning Path for Foundational Patterns

### Step 1: Start with Hashing (1-2 days)
- Easiest to understand and implement
- High success rate in interviews
- Builds confidence for more complex patterns

### Step 2: Master Two Pointers (2-3 days)
- Learn both opposite and same-direction variations
- Practice with arrays and linked lists
- Essential foundation for many advanced techniques

### Step 3: Binary Search Mastery (3-4 days)  
- Start with basic binary search
- Progress to search space reduction problems
- Learn the template-based approach for consistency

### Step 4: Sliding Window Expertise (4-5 days)
- Begin with fixed-size windows
- Advance to variable-size windows
- Combine with hashing for string problems

## ⚡ Quick Decision Guide

**Given a problem, ask:**

1. **Need fast lookup?** → Hashing
2. **Working with sorted data?** → Binary Search  
3. **Need to process pairs/relationships?** → Two Pointers
4. **Optimizing subarray/substring?** → Sliding Window

## 🎯 Mastery Checklist

- [ ] Can implement basic hash table operations
- [ ] Can identify when to use opposite vs same-direction pointers  
- [ ] Can write binary search without off-by-one errors
- [ ] Can implement both fixed and variable sliding windows
- [ ] Can combine patterns (e.g., sliding window + hashing)
- [ ] Can solve 80%+ of problems using these 4 patterns

---

**Next Step**: Once comfortable with foundational patterns, progress to [Data Structure Patterns](../02-data-structure-patterns/) to learn how data structure choice affects algorithmic approach.