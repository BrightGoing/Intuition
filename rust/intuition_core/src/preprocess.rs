use std::fs;
use std::path::Path;

use tree_sitter::Parser;

fn preprocess(path: &Path) {
    let source_code: String = fs::read_to_string(path).expect("Cloud read");
    let mut parser = Parser::new();
    let language = codebook_tree_sitter_latex::LANGUAGE;
    parser
        .set_language(&language.into())
        .expect("Error loading Latex parser");
    let mut tree = parser.parse(source_code, None).unwrap();
    let root_node = tree.root_node();
}
