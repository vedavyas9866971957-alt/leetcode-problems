class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        string s1="";
        for(int i=0;i<words.size();i++){
            if(s==s1){
                return true;
            }
            s1.append(words[i]);
        }
        if(s==s1){
                return true;
            }
        return false;
    }
};