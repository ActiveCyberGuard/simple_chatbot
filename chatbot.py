print("বটঃ স্বাগতম! আপনাকে কিভাবে সাহায্য করতে পারি? ।(exit লিখলে বন্ধ হবে)")

while True:
    user=input("আপনিঃ ").lower()
    
    if "hello" in user or "হ্যালো" in user:
        print("বটঃ হ্যালো! আমি কিভাবে সাহায্য করতে পারি?")
    elif "price" in user or  "দাম" in user or "dam" in user or "dam koto" in user:
        print("বটঃ কোন পণ্যের দাম জানতে চান?(মোবাইল/ল্যাপ্টপ)")
    elif "mobile" in user or "মোবাইল" in user:
        print("বটঃ আমাদের মোবাইলের দাম শুরু ১৫০০ টাকা থেকে ।")
    elif "Laptop" in user or "ল্যাপটপ" in user:
        print("বটঃ আমাদের ল্যাপটপের দাম শুরু ৪৫০০০ টাকা থেকে ।")
    elif "help" in user or  "সাহায্য" in user:
        print("বটঃ আপনি দাম জানতে বা পণ্যের তথ্য জানতে পারেন।")
    elif user=="exit":
        print("বটঃধন্যবাদ! আবার আসবেন।")
    else:
        print("বটঃদুঃখিত,আমি বুঝতে পারিনি।")
