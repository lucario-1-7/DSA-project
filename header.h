struct node{
    struct node* child[26];
    int end_of_word;
    char meaning[256];
 };
 typedef struct node node;
node* load();
void unload_rec (node* dict_rem);
char* search(node *root, char* key);
void view();
void add(node* root);
int haveChildren(node* curr);
int deletion(node **curr, char* str);
void suggestionsRec(node* root, char prefix[]);
void autocomplete(node* root, char prefix[]);

