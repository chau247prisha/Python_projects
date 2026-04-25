def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")

    print()
    if 'apt' in kwargs:
        print(f"{kwargs.get('apt')}, {kwargs.get('street')} ")
    else:
        print({kwargs.get('street')})
    print(f"{kwargs.get('city')} {kwargs.get('state')}, {kwargs.get('zip')}")
              

    #pass

shipping_label("Dr.", "Spongebob", "Squarepants", "III",
               street="22 Bleeker St.",
               apt="24",
               city="Boston",
               state="MA",
               zip="12345")