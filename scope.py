


def check_scope():
    def do_local():
        test = "local test"
    def do_non_local():
        non_local_test
        test =  "non local test"
    def do_global():
        test = ("global")

        test = "defualt"
        do_local()
        print("test value after do local:" + test)#here print aavunna test is "defualt"
        do_non_local()
        print("test value after non do local"+test)#here test =  "non local test"

check_scope()

#here if we type print(  +test) the test will print as global test
#if we put it will be prnt whis is in the topmost
#if  we type non local ut will print which is in just top
#if we type local it will print what is inside