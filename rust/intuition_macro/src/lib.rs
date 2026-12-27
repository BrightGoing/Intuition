use proc_macro::TokenStream;

#[proc_macro]
pub fn intuition(_item: TokenStream) -> TokenStream {
    TokenStream::new()
}
