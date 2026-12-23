# Binary Tree Level Order Traversal

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given the `root` of a binary tree, return *the level order traversal of its nodes' values*. (i.e., from left to right, level by level).

 

 **Example 1:** 

```
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]

```

 **Example 2:** 

```
Input: root = [1]
Output: [[1]]

```

 **Example 3:** 

```
Input: root = []
Output: []

```

 

 **Constraints:** 

- The number of nodes in the tree is in the range `[0, 2000]`.
- `-1000 <= Node.val <= 1000`

## Solution

**Language:** Java  
**Runtime:** 1 ms (beats 99.93%)  
**Memory:** 46.3 MB (beats 41.29%)  
**Submitted:** 2026-12-23T08:33:05.572Z  

```java
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        Queue<TreeNode> q = new LinkedList<>();
        List<List<Integer>> result = new ArrayList<>();
        if(root==null)return result;
        q.add(root);
        while(!q.isEmpty()){
            List<Integer> sublist= new ArrayList<>();
            int s = q.size();
            for(int i=0;i<s;i++){
                  TreeNode current = q.poll();

                  sublist.add(current.val);
                  if(current.left!=null){
                    q.add(current.left);
                  }
                  if(current.right!=null){
                    q.add(current.right);
                  }
            }
            result.add(sublist);

           

        }
        return result;
        
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/binary-tree-level-order-traversal/)