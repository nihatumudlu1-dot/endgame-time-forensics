#include <iostream>
#include <string>

int piece_value(char c) {
    switch (c) {
        case 'Q': return 900; case 'q': return -900;
        case 'R': return 500; case 'r': return -500;
        case 'B': return 330; case 'b': return -330;
        case 'N': return 320; case 'n': return -320;
        case 'P': return 100; case 'p': return -100;
        default: return 0;
    }
}

int main() {
    std::string fen_board = "8/8/8/4k3/8/4K3/4P3/8";
    int score = 0;
    for (char c : fen_board) {
        score += piece_value(c);
    }
    std::cout << "Material balance (cp): " << score << "\n";
    return 0;
}
