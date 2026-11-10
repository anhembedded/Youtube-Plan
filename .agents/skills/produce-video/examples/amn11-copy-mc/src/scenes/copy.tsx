/* AMN-11 Motion Canvas demo (EPIC-008B, D-042): the same story as the Manim spike, built to show what is
   different about Motion Canvas:
   1. Code edits animate token by token (code.edit with replace/insert): only the changed text moves.
   2. Signals: arrows and colours are functions of the nodes and of one state signal; move a node or flip the
      state and every dependent arrow, label and colour updates by itself.
   3. Flexbox layout for panels; time events (waitUntil) that the editor lets you drag onto the voice track. */
import {makeScene2D, Code, Rect, Txt, Line, Layout, LezerHighlighter, replace, insert} from '@motion-canvas/2d';
import {all, chain, createRef, createSignal, waitFor, waitUntil, Vector2, easeInOutCubic} from '@motion-canvas/core';
import {parser} from '@lezer/python';

Code.defaultHighlighter = new LezerHighlighter(parser);
const FONT = 'Be Vietnam Pro', MONO = 'DejaVu Sans Mono';
const GOLD = '#DEB45A', RED = '#FF5C5C', YEL = '#F2D45C', GREY = '#AAB2BA';

export default makeScene2D(function* (view) {
  const title = createRef<Txt>(), code = createRef<Code>(), note = createRef<Txt>(), tag = createRef<Txt>();
  const a = createRef<Rect>(), b = createRef<Rect>(), sock = createRef<Rect>(), conn = createRef<Rect>();
  const open = createSignal(true);          // one state signal drives every colour below
  const shared = createSignal(false);
  const sockColor = () => (!open() ? RED : shared() ? YEL : '#FFFFFF');
  const node = (ref, label, pos: [number, number], color: () => string, mono = false) => (
    <Rect ref={ref} position={pos} width={400} height={130} radius={20} lineWidth={5} stroke={color} fill={'#1C2228'}>
      <Txt text={label} fontFamily={mono ? MONO : FONT} fontSize={44} fill={color} />
    </Rect>
  );
  // arrows are functions of the node positions: they follow any move with no extra code
  const arrow = (from: () => Rect, to: () => Rect, color: () => string) => (
    <Line endArrow lineWidth={7} arrowSize={22} stroke={color} opacity={() => from().opacity()}
      points={() => [from().position().add(new Vector2(0, 65)), to().position().add(new Vector2(0, -70))]} />
  );   // position and opacity both follow the source node: no per-step bookkeeping

  view.add(
    <Layout direction={'column'} alignItems={'center'} gap={40} y={-600} layout>
      <Txt ref={title} fontFamily={FONT} fontWeight={700} fontSize={74} fill={'#FFFFFF'} textAlign={'center'}
        text={'Bạn nghĩ deep copy\nchép luôn mọi thứ?'} />
      <Rect fill={'#1C2228'} radius={16} padding={36}>
        <Code ref={code} fontFamily={MONO} fontSize={36}
          code={'a = Client()   # giữ một socket\nb = copy.copy(a)\nb.sock is a.sock   # True'} />
      </Rect>
      <Txt ref={note} fontFamily={FONT} fontWeight={700} fontSize={50} fill={GOLD} textAlign={'center'} text={''} />
    </Layout>,
  );
  // demo-only badge naming the Motion Canvas strength shown at each step (not part of a real video)
  view.add(<Rect y={880} fill={'#2A3440'} radius={14} padding={[14, 26]} layout>
    <Txt ref={tag} fontFamily={FONT} fontSize={34} fill={'#7FD1FF'} text={'Motion Canvas'} />
  </Rect>);
  view.add(<Line points={[[-470, 470], [470, 470]]} stroke={'#666'} lineWidth={3} lineDash={[16, 12]} />);
  view.add(<Txt x={-230} y={425} fontFamily={FONT} fontSize={34} fill={GREY} text={'Bộ nhớ chương trình'} />);
  view.add(<Txt x={-240} y={515} fontFamily={FONT} fontSize={34} fill={GREY} text={'Hệ điều hành, mạng'} />);
  view.add(node(a, 'a', [-260, -40], () => '#FFFFFF'));
  view.add(node(b, 'b', [700, -40], () => '#FFFFFF'));               // starts off screen, slides in
  view.add(node(sock, 'socket fd=3', [0, 260], sockColor, true));
  view.add(node(conn, 'kết nối TCP', [0, 680], () => (open() ? '#FFFFFF' : RED)));
  view.add(arrow(() => a(), () => sock(), sockColor));
  view.add(arrow(() => b(), () => sock(), sockColor));
  view.add(arrow(() => sock(), () => conn(), () => (open() ? GREY : RED)));

  // captions change by fading out and in, never by morphing letters (lesson from the Manim spike)
  function* say(t: string, d: number) { yield* note().opacity(0, d / 2); note().text(t); yield* note().opacity(1, d / 2); }

  yield* waitUntil('shallow');
  tag().text('① Mũi tên tự bám theo đối tượng');
  // strength 2: slide b in; both of its arrows follow the move by themselves
  yield* all(b().position([260, -40], 1, easeInOutCubic), shared(true, 0.6));
  yield* say('Shallow copy: dùng chung một socket', 0.6);
  yield* waitFor(1.2);

  yield* waitUntil('close');
  tag().text('② Code thêm dòng, từng token');
  // strength 1: append one line of code, token by token
  yield* code().code.edit(0.9)`a = Client()   # giữ một socket\nb = copy.copy(a)\nb.sock is a.sock   # True${insert('\na.sock.close()   # b.sock.fileno() → -1')}`;
  tag().text('③ Một tín hiệu đổi màu cả hệ');
  // strength 2: one signal flip recolours the socket, the connection and every arrow
  yield* open(false, 0.5);
  yield* say('a đóng socket… b cũng mất kết nối', 0.6);
  yield* waitFor(1.4);

  yield* waitUntil('deep');
  tag().text('④ Chỉ phần code khác mới đổi');
  yield* all(open(true, 0.4), shared(false, 0.4), b().opacity(0, 0.6));
  // strength 1 again: only "copy" -> "deepcopy" and the result line change; the rest stays still
  yield* code().code.edit(1.2)`a = Client()   # giữ một socket\nb = copy.${replace('copy', 'deepcopy')}(a)\n${replace('b.sock is a.sock   # True', "# TypeError: cannot pickle 'socket' object")}${replace('\na.sock.close()   # b.sock.fileno() → -1', '')}`;
  tag().text('⑤ Tô sáng đúng vùng code');
  yield* code().selection(code().findFirstRange(/TypeError.*/g), 0.6);
  yield* say('Deep copy chép được dữ liệu,\nkhông chép được kết nối', 0.6);
  yield* waitFor(1.6);

  yield* waitUntil('end');
  yield* all(...view.children().map(c => c.opacity(0, 0.6)));
  view.add(<Txt fontFamily={FONT} fontWeight={700} fontSize={64} fill={GOLD} textAlign={'center'} opacity={0}
    text={'Copy không phải\nchép bộ nhớ.\n\nCopy là chuyện\nai sở hữu tài nguyên.'} />);
  yield* view.children()[view.children().length - 1].opacity(1, 0.8);
  yield* waitFor(2.2);
});
