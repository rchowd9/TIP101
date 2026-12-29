def find_nth_from_end(head, n):
25    # Write your code here
26    
27        
28    main_ptr = head
29    ref_ptr = head
30    
31    for i in range(n):
32        if main_ptr is None:
33            return None
34        main_ptr = main_ptr.next
35        
36    while main_ptr is not None:
37        main_ptr = main_ptr.next
38        ref_ptr = ref_ptr.next
39        
40    return ref_ptr.value if ref_ptr else None
