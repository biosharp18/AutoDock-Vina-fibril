#include "vina.h"

int main() {
    Vina vina("vina");
    vina.set_receptor("../../../test_data/6HRE.pdbqt", "");
    vina.set_ligand_from_file("../../../test_data/GTP1.pdbqt"); //precalculates byatom
    vina.compute_vina_maps(185.94, 150.37, 152.89, 20, 20, 20, 0.5, false); //precalculates vina maps
    vina.global_search(1, 4, 0.1, 10);
    //monte_carlo -> quasi_newton -> mode.eval_deriv -> (cache.eval_deriv -> grid.evaluate_aux (ligand-receptor) + model.eval_interacting_pairs_deriv (ligand-ligand)) 

}